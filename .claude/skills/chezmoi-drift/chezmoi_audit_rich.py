"""chezmoi-audit — Pretty chezmoi diagnostic report using Rich.

Read-only diagnostic report for chezmoi with colorful tables, panels, and
syntax-highlighted diffs.

Usage:
    uvx --from .claude/skills/chezmoi-drift chezmoi-audit              # health + drift summary
    uvx --from .claude/skills/chezmoi-drift chezmoi-audit --drift       # also show full diff
    uvx --from .claude/skills/chezmoi-drift chezmoi-audit --managed     # also list managed entries
    uvx --from .claude/skills/chezmoi-drift chezmoi-audit --all         # everything
    uvx --from .claude/skills/chezmoi-drift chezmoi-audit --report      # structured JSON for Claude
"""

import argparse
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import PurePosixPath

from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from rich.table import Table
from rich.text import Text
from rich.tree import Tree

console = Console()


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def run_chezmoi(*args: str) -> str:
    """Run a chezmoi command and return stdout. Never mutates state."""
    result = subprocess.run(
        ["chezmoi", *args],
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def run_chezmoi_ok(*args: str) -> tuple[bool, str]:
    """Run chezmoi, return (success, stdout)."""
    result = subprocess.run(
        ["chezmoi", *args],
        capture_output=True,
        text=True,
    )
    return result.returncode == 0, result.stdout.strip()


# ---------------------------------------------------------------------------
# Parsers
# ---------------------------------------------------------------------------

DOCTOR_RESULT_STYLES = {
    "ok": "green",
    "warning": "yellow",
    "info": "blue",
    "error": "red bold",
}


def parse_doctor(output: str) -> list[tuple[str, str, str]]:
    """Parse `chezmoi doctor` output into (result, check, message) tuples."""
    rows: list[tuple[str, str, str]] = []
    for line in output.splitlines():
        # Skip the header line
        if line.startswith("RESULT") or not line.strip():
            continue
        parts = line.split(None, 2)
        if len(parts) >= 3:
            rows.append((parts[0], parts[1], parts[2]))
        elif len(parts) == 2:
            rows.append((parts[0], parts[1], ""))
    return rows


STATUS_CHAR_STYLES = {
    "M": ("yellow", "Modified"),
    "A": ("green", "Added"),
    "D": ("red", "Deleted"),
    "R": ("cyan", "Run script"),
}


def parse_status(output: str) -> list[tuple[str, str, str]]:
    """Parse `chezmoi status` output into (col1, col2, path) tuples."""
    rows: list[tuple[str, str, str]] = []
    for line in output.splitlines():
        if len(line) < 3:
            continue
        col1 = line[0]
        col2 = line[1]
        path = line[2:].strip()
        rows.append((col1, col2, path))
    return rows


def build_file_tree(paths: list[str], label: str) -> Tree:
    """Group a flat list of paths into a Rich Tree by top-level directory."""
    tree = Tree(f"[bold]{label}[/bold]")
    groups: dict[str, list[str]] = defaultdict(list)
    for p in paths:
        parts = PurePosixPath(p).parts
        if len(parts) > 1:
            groups[parts[0]].append(str(PurePosixPath(*parts[1:])))
        else:
            groups["~"].append(p)

    for group_name in sorted(groups):
        branch = tree.add(f"[bold cyan]{group_name}/[/bold cyan]")
        for item in sorted(groups[group_name]):
            branch.add(item)
    return tree


# ---------------------------------------------------------------------------
# Report helpers (--report mode)
# ---------------------------------------------------------------------------

# Patterns considered ephemeral / low-risk noise
_EPHEMERAL_PATTERNS = re.compile(
    r"(?i)(?:"
    r"\.db$|\.lck$|lock\.|\.mdb$|sessions\."
    r"|/Cache/|/GPUCache/|/blob_storage/"
    r"|\.log$|__pycache__|\.pyc$"
    r")"
)

# Active config directories whose drift is HIGH risk
_HIGH_RISK_DIRS = {
    "wezterm", "karabiner", "zsh", "bash", "tmux", "vim", "nvim",
    "ssh", "fish", "starship", "alacritty", "kitty", "hyper",
}


def parse_diff_per_file(diff_output: str) -> dict[str, str]:
    """Split `chezmoi diff` output into per-file sections.

    Returns {path: diff_text} mapping.
    """
    sections: dict[str, str] = {}
    if not diff_output:
        return sections

    # Split on the "diff --git a/..." header lines
    parts = re.split(r"(?=^diff --git a/)", diff_output, flags=re.MULTILINE)
    for part in parts:
        if not part.strip():
            continue
        # Extract path from "diff --git a/<path> b/<path>"
        m = re.match(r"diff --git a/(.+?) b/", part)
        if m:
            path = m.group(1)
            sections[path] = part
    return sections


def summarize_diff_section(path: str, diff_text: str) -> dict:
    """Summarize a single file's diff section."""
    if "Binary files" in diff_text:
        return {"type": "binary", "lines_added": 0, "lines_removed": 0, "key_changes": []}

    lines_added = 0
    lines_removed = 0
    key_changes: list[str] = []

    for line in diff_text.splitlines():
        if line.startswith("+") and not line.startswith("+++"):
            lines_added += 1
            # Extract key=value changes for common config patterns
            kv = re.match(r"^\+\s*(\w[\w_]*)\s*[=:]\s*(.+)", line)
            if kv:
                key_changes.append(f"{kv.group(1)}={kv.group(2).strip()}")
        elif line.startswith("-") and not line.startswith("---"):
            lines_removed += 1

    return {
        "type": "text",
        "lines_added": lines_added,
        "lines_removed": lines_removed,
        "key_changes": key_changes[:10],  # cap to avoid noise
    }


def group_drift_entries(entries: list[tuple[str, str, str]]) -> list[dict]:
    """Group raw (col1, col2, path) tuples into logical drift items.

    Entries sharing a common parent dir AND the same status code collapse
    into one group. Paths containing /.git/ group by the .git/ root.
    """
    # First pass: identify .git/ groups
    git_groups: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    normal: list[tuple[str, str, str]] = []

    for col1, col2, path in entries:
        git_idx = path.find("/.git/")
        if git_idx != -1:
            git_root = path[: git_idx + len("/.git")]
            git_groups[git_root].append((col1, col2, path))
        elif path.endswith("/.git"):
            git_groups[path].append((col1, col2, path))
        else:
            normal.append((col1, col2, path))

    items: list[dict] = []

    # Emit .git groups
    for root, group_entries in sorted(git_groups.items()):
        statuses = {(c1, c2) for c1, c2, _ in group_entries}
        status = "".join(sorted({c1 + c2 for c1, c2, _ in group_entries}))
        items.append({
            "path": root + "/",
            "status": status if len(statuses) == 1 else "mixed",
            "entry_count": len(group_entries),
            "entries": [p for _, _, p in group_entries],
            "is_group": True,
        })

    # Second pass: group normal entries by (parent_dir, status)
    dir_groups: dict[tuple[str, str], list[str]] = defaultdict(list)
    for col1, col2, path in normal:
        parent = str(PurePosixPath(path).parent)
        status = col1 + col2
        dir_groups[(parent, status)].append(path)

    for (parent, status), paths in sorted(dir_groups.items()):
        if len(paths) > 1:
            items.append({
                "path": parent + "/",
                "status": status,
                "entry_count": len(paths),
                "entries": sorted(paths),
                "is_group": True,
            })
        else:
            items.append({
                "path": paths[0],
                "status": status,
                "entry_count": 1,
                "entries": paths,
                "is_group": False,
            })

    return items


def classify_risk(item: dict) -> tuple[str, str]:
    """Classify a drift item as LOW, MEDIUM, or HIGH risk.

    Returns (level, reason).
    """
    path = item["path"]

    # LOW: .git/ subtrees inside managed paths
    if "/.git/" in path or path.endswith("/.git"):
        return ("LOW", "embedded .git directory — ephemeral repository metadata")

    # LOW: ephemeral file patterns
    if _EPHEMERAL_PATTERNS.search(path):
        return ("LOW", "ephemeral runtime data (database, lock, cache)")

    # LOW: DA/AD bulk groups (deleted-then-added or vice versa — usually scaffolding)
    status = item.get("status", "").strip()
    if status in ("DA", "AD") and item.get("entry_count", 1) > 2:
        return ("LOW", f"bulk {status} group — likely stale scaffolding")

    # HIGH: known active config directories
    parts = PurePosixPath(path).parts
    for part in parts:
        if part.lower() in _HIGH_RISK_DIRS:
            return ("HIGH", f"active config directory ({part}) — may affect shell/editor/terminal")

    # HIGH: git config at top level
    if "git/config" in path or path.endswith(".gitconfig"):
        return ("HIGH", "git configuration — affects version control behavior")

    return ("MEDIUM", "configuration file with potential behavioral impact")


def generate_remediation(item: dict) -> list[dict]:
    """Generate remediation options for a drift item."""
    path = item["path"]
    risk, _ = classify_risk(item)
    cmds: list[dict] = []

    # Normalize path for chezmoi commands — strip trailing slash for forget
    clean_path = path.rstrip("/")
    home_path = f"~/{clean_path}"

    if risk == "LOW":
        cmds.append({
            "action": "forget",
            "description": "Stop tracking this path",
            "command": f"chezmoi forget {home_path}",
        })
        return cmds

    # For text files / groups, offer review + both directions
    cmds.append({
        "action": "review",
        "description": "Review the full diff",
        "command": f"chezmoi diff {home_path}",
    })
    cmds.append({
        "action": "accept_target",
        "description": "Accept chezmoi's target state (overwrite local)",
        "command": f"chezmoi apply {home_path}",
    })
    cmds.append({
        "action": "keep_local",
        "description": "Keep local state as source of truth",
        "command": f"chezmoi add {home_path}",
    })

    return cmds


def build_report() -> dict:
    """Assemble the full structured JSON report."""
    version = run_chezmoi("--version")
    source = run_chezmoi("source-path")

    # Health
    _, doctor_output = run_chezmoi_ok("doctor")
    doctor_rows = parse_doctor(doctor_output)
    warnings = [
        {"check": check, "message": msg}
        for result, check, msg in doctor_rows
        if result == "warning"
    ]
    errors = [
        {"check": check, "message": msg}
        for result, check, msg in doctor_rows
        if result == "error"
    ]

    # Drift
    clean, _ = run_chezmoi_ok("verify")
    drift_items: list[dict] = []
    raw_entry_count = 0

    if not clean:
        _, status_output = run_chezmoi_ok("status")
        status_rows = parse_status(status_output)
        raw_entry_count = len(status_rows)

        # Get diff for summaries
        _, diff_output = run_chezmoi_ok("diff")
        diff_sections = parse_diff_per_file(diff_output)

        # Group entries
        grouped = group_drift_entries(status_rows)

        for item in grouped:
            risk_level, risk_reason = classify_risk(item)
            remediation = generate_remediation(item)

            # Attach diff summaries for each entry in the group
            diff_summaries: list[dict] = []
            for entry_path in item["entries"]:
                if entry_path in diff_sections:
                    summary = summarize_diff_section(entry_path, diff_sections[entry_path])
                    summary["path"] = entry_path
                    diff_summaries.append(summary)

            drift_items.append({
                "path": item["path"],
                "status": item["status"],
                "entry_count": item["entry_count"],
                "is_group": item["is_group"],
                "entries": item["entries"],
                "risk": risk_level,
                "risk_reason": risk_reason,
                "diff_summary": diff_summaries,
                "remediation": remediation,
            })

    # Asset counts
    file_count = len(run_chezmoi("managed", "--include=files").splitlines())
    dir_count = len(run_chezmoi("managed", "--include=dirs").splitlines())
    symlink_count = len(run_chezmoi("managed", "--include=symlinks").splitlines())

    return {
        "version": version,
        "source_dir": source,
        "health": {
            "warnings": warnings,
            "errors": errors,
        },
        "drift": {
            "clean": clean,
            "raw_entry_count": raw_entry_count,
            "items": drift_items,
        },
        "asset_counts": {
            "files": file_count,
            "directories": dir_count,
            "symlinks": symlink_count,
            "total": file_count + dir_count + symlink_count,
        },
    }


# ---------------------------------------------------------------------------
# Sections
# ---------------------------------------------------------------------------

def section_header() -> None:
    """Version and source directory in a header panel."""
    version = run_chezmoi("--version")
    source = run_chezmoi("source-path")
    content = Text()
    content.append("Version:  ", style="dim")
    content.append(version + "\n", style="bold")
    content.append("Source:   ", style="dim")
    content.append(source, style="bold")
    console.print()
    console.print(Panel(content, title="chezmoi", border_style="blue", box=box.DOUBLE))


def section_health() -> None:
    """Health check table from `chezmoi doctor`."""
    ok, output = run_chezmoi_ok("doctor")
    rows = parse_doctor(output)

    table = Table(
        title="Health Check",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold",
        title_style="bold",
    )
    table.add_column("Result", width=10)
    table.add_column("Check", style="white", no_wrap=True)
    table.add_column("Message")

    for result, check, message in rows:
        style = DOCTOR_RESULT_STYLES.get(result, "white")
        table.add_row(
            Text(result, style=style),
            check,
            message,
        )

    console.print()
    console.print(table)


def section_drift() -> None:
    """Drift summary: clean/dirty status + status table."""
    clean, _ = run_chezmoi_ok("verify")

    if clean:
        console.print()
        console.print(
            Panel(
                "[bold green]CLEAN[/bold green] -- all targets match their target state.",
                title="Drift Check",
                border_style="green",
                box=box.ROUNDED,
            )
        )
        return

    # Drift detected -- show status table
    _, status_output = run_chezmoi_ok("status")
    rows = parse_status(status_output)

    console.print()
    console.print(
        Panel(
            f"[bold red]DRIFT DETECTED[/bold red] -- [white]{len(rows)} entries differ from target state.[/white]",
            title="Drift Check",
            border_style="red",
            box=box.ROUNDED,
        )
    )

    if rows:
        table = Table(box=box.SIMPLE_HEAVY, show_header=True, header_style="bold")
        table.add_column("Local", width=7, justify="center")
        table.add_column("Target", width=7, justify="center")
        table.add_column("Path")

        for col1, col2, path in rows:
            c1_style = STATUS_CHAR_STYLES.get(col1, ("dim", ""))[0]
            c2_style = STATUS_CHAR_STYLES.get(col2, ("dim", ""))[0]
            c1_display = col1 if col1.strip() else "-"
            c2_display = col2 if col2.strip() else "-"
            table.add_row(
                Text(c1_display, style=c1_style),
                Text(c2_display, style=c2_style),
                path,
            )

        console.print(table)


def section_drift_diff() -> None:
    """Full diff output with syntax highlighting."""
    _, diff_output = run_chezmoi_ok("diff")
    if not diff_output:
        console.print()
        console.print("[dim]No diff output.[/dim]")
        return

    console.print()
    console.print(
        Panel(
            Syntax(diff_output, "diff", theme="monokai", word_wrap=True),
            title="Drift Details",
            border_style="yellow",
            box=box.ROUNDED,
        )
    )


def section_managed() -> None:
    """Tree view of managed files, dirs, and symlinks."""
    files = run_chezmoi("managed", "--include=files").splitlines()
    dirs = run_chezmoi("managed", "--include=dirs").splitlines()
    symlinks = run_chezmoi("managed", "--include=symlinks").splitlines()

    console.print()
    if files:
        console.print(build_file_tree(files, f"Managed Files ({len(files)})"))
    if dirs:
        console.print()
        console.print(build_file_tree(dirs, f"Managed Directories ({len(dirs)})"))
    if symlinks:
        console.print()
        console.print(build_file_tree(symlinks, f"Managed Symlinks ({len(symlinks)})"))


def section_counts() -> None:
    """Asset count summary table."""
    file_count = len(run_chezmoi("managed", "--include=files").splitlines())
    dir_count = len(run_chezmoi("managed", "--include=dirs").splitlines())
    symlink_count = len(run_chezmoi("managed", "--include=symlinks").splitlines())
    total = file_count + dir_count + symlink_count

    table = Table(box=box.ROUNDED, show_header=False, title="Asset Counts", title_style="bold")
    table.add_column("Type", style="bold")
    table.add_column("Count", justify="right", style="cyan")

    table.add_row("Files", str(file_count))
    table.add_row("Directories", str(dir_count))
    table.add_row("Symlinks", str(symlink_count))
    table.add_row("[bold]Total[/bold]", f"[bold]{total}[/bold]")

    console.print()
    console.print(table)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Pretty chezmoi diagnostic report")
    parser.add_argument("--drift", action="store_true", help="Show full diff details")
    parser.add_argument("--managed", action="store_true", help="List all managed entries")
    parser.add_argument("--all", action="store_true", help="Show everything")
    parser.add_argument("--report", action="store_true", help="Output structured JSON report")
    args = parser.parse_args()

    if args.report:
        report = build_report()
        print(json.dumps(report, indent=2))
        return

    if args.all:
        args.drift = True
        args.managed = True

    section_header()
    section_health()
    section_drift()

    if args.drift:
        section_drift_diff()

    if args.managed:
        section_managed()

    section_counts()
    console.print()


if __name__ == "__main__":
    main()
