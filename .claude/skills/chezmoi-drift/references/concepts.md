# Chezmoi Concepts Reference

## Key Terminology

| Term | Meaning |
|------|---------|
| **Source state** | Desired state stored in `~/.local/share/chezmoi` |
| **Destination state** | Actual current state on disk (home directory `~`) |
| **Target state** | Computed desired state (source + config + templates) |
| **Source directory** | Where chezmoi stores source state (`~/.local/share/chezmoi`) |
| **Config file** | Machine-specific data, default `~/.config/chezmoi/chezmoi.toml` |
| **Working tree** | Git working tree, normally same as source directory |

## Source State Filename Encoding

Chezmoi encodes file attributes in source filenames using prefixes and suffixes.

### Prefixes (order matters)

| Prefix | Effect |
|--------|--------|
| `dot_` | Leading dot (e.g., `dot_bashrc` -> `.bashrc`) |
| `private_` | Remove group/world permissions |
| `readonly_` | Remove write permissions |
| `empty_` | Keep file even if empty |
| `encrypted_` | File is encrypted in source state |
| `executable_` | Add executable permissions |
| `exact_` | Directory: remove anything not in source state |
| `create_` | Only create if file doesn't exist |
| `modify_` | Script that modifies existing file |
| `remove_` | Remove the target entry |
| `run_` | Execute as script |
| `symlink_` | Create symlink |
| `once_` | Script: run only once |
| `onchange_` | Script: run when contents change |
| `before_` / `after_` | Script ordering |
| `literal_` | Stop parsing prefixes |
| `external_` | Ignore attributes in children |

### Suffixes

| Suffix | Effect |
|--------|--------|
| `.tmpl` | Interpret as template |
| `.literal` | Stop parsing suffixes |
| `.age` / `.asc` | Stripped from encrypted files |

### Target Type -> Prefix Order

| Target type | Allowed prefixes (in order) |
|-------------|----------------------------|
| Directory | `remove_`, `external_`, `exact_`, `private_`, `readonly_`, `dot_` |
| Regular file | `encrypted_`, `private_`, `readonly_`, `empty_`, `executable_`, `dot_` |
| Create file | `create_`, `encrypted_`, `private_`, `readonly_`, `empty_`, `executable_`, `dot_` |
| Modify file | `modify_`, `encrypted_`, `private_`, `readonly_`, `executable_`, `dot_` |
| Script | `run_`, `once_` or `onchange_`, `before_` or `after_` |
| Symlink | `symlink_`, `dot_` |

### Examples

| Source filename | Target path | Notes |
|----------------|-------------|-------|
| `dot_bashrc` | `~/.bashrc` | Regular file |
| `private_dot_ssh/` | `~/.ssh/` | Private directory |
| `executable_dot_local/bin/myscript` | `~/.local/bin/myscript` | Executable file |
| `encrypted_private_dot_netrc` | `~/.netrc` | Encrypted + private |
| `exact_dot_config/` | `~/.config/` | Exact directory |
| `symlink_dot_zshrc` | `~/.zshrc` | Symlink |
| `run_once_install-packages.sh` | (script) | Run-once script |

## Entry Type Filters

Used with `--include` and `--exclude` flags on `managed`, `status`, `diff`, `verify`, etc.

| Type | Description |
|------|-------------|
| `all` | All entries |
| `none` | No entries |
| `dirs` | Directories |
| `files` | Files |
| `remove` | Removes |
| `scripts` | Scripts |
| `symlinks` | Symbolic links |
| `always` | Scripts that always run |
| `encrypted` | Encrypted entries |
| `externals` | External entries |
| `templates` | Templates |

Prefix with `no` to negate (e.g., `scripts,noalways`).
