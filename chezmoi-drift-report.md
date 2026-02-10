# Chezmoi Drift Report

*Generated 2026-02-06 22:41*

- **chezmoi version**: chezmoi version v2.67.1, commit 5cda5a8a118f2eff0c786c3d45c82669735a346b, built at 2025-11-26T22:53:54Z, built by Homebrew
- **Source directory**: `/Users/mike/.local/share/chezmoi/home`

## Health

- **WARNING** latest-version: v2.69.3
- **WARNING** source-dir: ~/.local/share/chezmoi is a git working tree (dirty)
- **WARNING** suspicious-entries: ~/.local/share/chezmoi/home/.chezmoi.toml
- **WARNING** working-tree: ~/.local/share/chezmoi is a git working tree (dirty)

## Drift

**34 raw entries** collapse into **8 logical items**.

### Summary

| # | Path | Status | Risk | Entries |
|---|------|--------|------|---------|
| 1 | `.config/cookiecutter/ml-experiment/.git/` | `DA` | **LOW** | 27 (27) |
| 2 | `.cookiecutterrc` | `MM` | **MEDIUM** | 1 |
| 3 | `.claude/CLAUDE.md` | `MM` | **MEDIUM** | 1 |
| 4 | `.config/copyparty/sessions.db` | `MM` | **LOW** | 1 |
| 5 | `.config/just/justfile` | `MM` | **MEDIUM** | 1 |
| 6 | `.config/karabiner/karabiner.json` | `MM` | **HIGH** | 1 |
| 7 | `.config/wezterm/wezterm.lua` | `MM` | **HIGH** | 1 |
| 8 | `.config/zed/prompts/prompts-library-db.0.mdb/lock.mdb` | `MM` | **LOW** | 1 |

### Per-Item Details

#### 1. `.config/cookiecutter/ml-experiment/.git/`

- **Risk**: LOW -- embedded .git directory — ephemeral repository metadata
- **Status**: `DA`
- **Grouped entries**: 27
- **Diff**: +886/-0 lines across 27 text file(s)
- **Key changes**: `ref=refs/heads/master`, `repositoryformatversion=0`, `filemode=true`, `bare=false`, `logallrefupdates=true`, `ignorecase=true`, `precomposeunicode=true`, `url=git@github.com:mikewaters/ml-experiment.git`

**Remediation:**

- Stop tracking this path: `chezmoi forget ~/.config/cookiecutter/ml-experiment/.git`

#### 2. `.cookiecutterrc`

- **Risk**: MEDIUM -- configuration file with potential behavioral impact
- **Status**: `MM`
- **Diff**: +1/-1 lines across 1 text file(s)
- **Key changes**: `cookiecutters_dir="/Users/mike/.config/cookiecutters"`

**Remediation:**

- Review the full diff: `chezmoi diff ~/.cookiecutterrc`
- Accept chezmoi's target state (overwrite local): `chezmoi apply ~/.cookiecutterrc`
- Keep local state as source of truth: `chezmoi add ~/.cookiecutterrc`

#### 3. `.claude/CLAUDE.md`

- **Risk**: MEDIUM -- configuration file with potential behavioral impact
- **Status**: `MM`
- **Diff**: +29/-0 lines across 1 text file(s)

**Remediation:**

- Review the full diff: `chezmoi diff ~/.claude/CLAUDE.md`
- Accept chezmoi's target state (overwrite local): `chezmoi apply ~/.claude/CLAUDE.md`
- Keep local state as source of truth: `chezmoi add ~/.claude/CLAUDE.md`

#### 4. `.config/copyparty/sessions.db`

- **Risk**: LOW -- ephemeral runtime data (database, lock, cache)
- **Status**: `MM`
- **Diff**: 1 binary file(s)

**Remediation:**

- Stop tracking this path: `chezmoi forget ~/.config/copyparty/sessions.db`

#### 5. `.config/just/justfile`

- **Risk**: MEDIUM -- configuration file with potential behavioral impact
- **Status**: `MM`
- **Diff**: +0/-24 lines across 1 text file(s)

**Remediation:**

- Review the full diff: `chezmoi diff ~/.config/just/justfile`
- Accept chezmoi's target state (overwrite local): `chezmoi apply ~/.config/just/justfile`
- Keep local state as source of truth: `chezmoi add ~/.config/just/justfile`

#### 6. `.config/karabiner/karabiner.json`

- **Risk**: HIGH -- active config directory (karabiner) — may affect shell/editor/terminal
- **Status**: `MM`
- **Diff**: +0/-30 lines across 1 text file(s)

**Remediation:**

- Review the full diff: `chezmoi diff ~/.config/karabiner/karabiner.json`
- Accept chezmoi's target state (overwrite local): `chezmoi apply ~/.config/karabiner/karabiner.json`
- Keep local state as source of truth: `chezmoi add ~/.config/karabiner/karabiner.json`

#### 7. `.config/wezterm/wezterm.lua`

- **Risk**: HIGH -- active config directory (wezterm) — may affect shell/editor/terminal
- **Status**: `MM`
- **Diff**: +5/-18 lines across 1 text file(s)

**Remediation:**

- Review the full diff: `chezmoi diff ~/.config/wezterm/wezterm.lua`
- Accept chezmoi's target state (overwrite local): `chezmoi apply ~/.config/wezterm/wezterm.lua`
- Keep local state as source of truth: `chezmoi add ~/.config/wezterm/wezterm.lua`

#### 8. `.config/zed/prompts/prompts-library-db.0.mdb/lock.mdb`

- **Risk**: LOW -- ephemeral runtime data (database, lock, cache)
- **Status**: `MM`
- **Diff**: 1 binary file(s)

**Remediation:**

- Stop tracking this path: `chezmoi forget ~/.config/zed/prompts/prompts-library-db.0.mdb/lock.mdb`

### Risk Assessment

**HIGH** (2 items)

- #6 `.config/karabiner/karabiner.json` -- active config directory (karabiner) — may affect shell/editor/terminal
- #7 `.config/wezterm/wezterm.lua` -- active config directory (wezterm) — may affect shell/editor/terminal

> Review diffs carefully before acting. These affect active shell, editor, or terminal behavior.

**MEDIUM** (3 items)

- #2 `.cookiecutterrc` -- configuration file with potential behavioral impact
- #3 `.claude/CLAUDE.md` -- configuration file with potential behavioral impact
- #5 `.config/just/justfile` -- configuration file with potential behavioral impact

> Decide per-file whether local or source state is canonical.

**LOW / Noise** (3 items, 29 raw entries)

- #1 `.config/cookiecutter/ml-experiment/.git/` -- embedded .git directory — ephemeral repository metadata
- #4 `.config/copyparty/sessions.db` -- ephemeral runtime data (database, lock, cache)
- #8 `.config/zed/prompts/prompts-library-db.0.mdb/lock.mdb` -- ephemeral runtime data (database, lock, cache)

> Recommend `chezmoi forget` to stop tracking. Eliminates 29 of 34 drift entries (85% of noise).

## Asset Counts

| Type | Count |
|------|-------|
| Files | 111 |
| Directories | 60 |
| Symlinks | 0 |
| **Total** | **171** |

