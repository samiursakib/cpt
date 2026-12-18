# Architecture and locations

The CLI parses flags, resolves paths, selects a template and optionally starts an editor. Both integrations call `cpt --run DIRECTORY`. A problem needs exactly one supported main file and regular input and output files. Use only trusted code. The runner executes programs with your account permissions.

| Component | Installed location |
|---|---|
| Command | `~/.local/bin/cpt` → `~/.local/share/cpt/cpt` |
| Templates | `~/.local/share/cpt/templates/` |
| Argument parser and picker | `~/.local/share/cpt/cases.py` and `picker.py` |
| Neovim session | `~/.local/share/cpt/layout.lua` |
| VSCodium extension | `~/.vscode-oss/extensions/local.cpt-0.1.0/` |
| Editor opening requests | `~/.local/share/cpt/state/` |
| Migration backups | `~/.local/share/cpt/backup/` and `rust-backup-*/` |
| Rust Analyzer project links | `cp-problems/.vscode/settings.json` in the configured workspace |
| Compiler caches | `go env GOCACHE`, Cargo target directories and `~/.cache/cpt/rust` for older JSON runners |

The [CLI](../cpt) reads the first line to select JSON preparation. [cases.py](../cases.py) decodes complete JSON values, groups arguments at blank lines and produces one array per case. Offline Rust uses a separate typed token encoding. [picker.py](../picker.py) handles interactive ambiguity.

Execution captures stdout in a temporary file and forwards stderr. After a successful exit the runner stages output in the problem directory and replaces output.txt atomically. It does not sandbox file writes made by the solution. Legacy Rust file-based programs run on copies of main.rs and input.txt.

[Back to CPT](../README.md)
