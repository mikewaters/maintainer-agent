"""chezmoi-audit — Pretty chezmoi diagnostic report using Rich.

Read-only diagnostic report for chezmoi with colorful tables, panels, and
syntax-highlighted diffs.

Usage:
    uvx --from .claude/skills/chezmoi-drift chezmoi-audit              # health + drift summary
    uvx --from .claude/skills/chezmoi-drift chezmoi-audit --drift       # also show full diff
    uvx --from .claude/skills/chezmoi-drift chezmoi-audit --managed     # also list managed entries
    uvx --from .claude/skills/chezmoi-drift chezmoi-audit --all         # everything
"""

import argparse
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
    args = parser.parse_args()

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
