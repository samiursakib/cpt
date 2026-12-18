# Troubleshooting

| Symptom | First check | Next action |
|---|---|---|
| Command missing | `command -v cpt` | Add ~/.local/bin to PATH and verify the executable link. |
| Missing runtime | `cpt --doctor` | Run the compiler in a terminal and check that the editor inherits PATH. |
| Wrong or missing problem | `pwd` | Browse at cp-problems or pass a relative directory. Check for exactly one main file and both text files. |
| Duplicate names | `cpt --open --py name` | Select a match or pass its full path. |
| Three panes absent | Check workspace trust and the local extension | Reload the window, open a problem file and run CPT: Open Problem Layout. |
| Shortcut fails | Run `:CptRun` or CPT: Run Solution | Try F6. See [terminal encodings](keyboard-shortcuts.md). |
| No diagnostics | Print a marker to stderr | Press F7 or check Output → CPT Diagnostics. |
| Output looks stale | Check completion status | Fix the last error. Save or discard manual edits to output.txt before rerunning. |
| First Go run takes time | Check the status indicator and `go env GOCACHE` | Let the compiler populate its cache. Compare a second run. |
| TypeScript syntax fails | `node --version` | Check for type stripping support and use erasable syntax. |
| Ruff I001 | Inspect generated Python imports | Place import json and import sys on separate sorted lines after the marker. Reconcile older templates with the source. |
| Invalid JSON | Check line one and quoting | Remove labels, quote strings and separate cases with blank lines. |
| Argument mismatch | Count complete JSON values in each case | Check the function signature and Rust read calls. |
| Storage error | `df -h . /tmp` and `df -i . /tmp` | Check both space and inodes. Preserve solutions and backups when reclaiming space. |

## Rust Analyzer cannot find projects

From cp-problems run `cargo metadata --offline --no-deps --format-version 1 --manifest-path rust/leetcode/Cargo.toml`. Repeat for CodeChef. If both manifests exist, merge this property into .vscode/settings.json and reload the window.

```json
{
  "rust-analyzer.linkedProjects": [
    "rust/codechef/Cargo.toml",
    "rust/leetcode/Cargo.toml"
  ]
}
```

Only list manifests present on your machine. VSCodium can use a bundled language server independently of the shell's rust-analyzer executable.

[Back to CPT](../README.md)
