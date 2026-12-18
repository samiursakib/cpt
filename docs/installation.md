# Installation

Use a Linux terminal in the extracted source directory. Python runs the CLI for every language. Put `~/.local/bin` on PATH. Install only the runtimes you use. This setup was tested with Python 3.14.10, Node 26.15.0, Go 1.27.5, rustc 1.92.0 and Neovim 0.13.0. These are observed versions. TypeScript requires Node support for `--experimental-strip-types`. Rust Cargo projects need Cargo. Optional `fzf` enables searchable selection.

```sh
export PATH="$HOME/.local/bin:$PATH"
python3 install.py
command -v cpt
cpt --doctor
```

Run as your normal user. The installer refuses existing installation targets. For an existing installation use [maintenance](maintenance.md). Persist the PATH change in your shell configuration if needed.

The installer creates platform directories under `/mnt/extra/cp-problems` if that directory exists. On another machine, create a directory named `cp-problems` anywhere. CPT creates needed subdirectories on demand. The installer does not generate Cargo manifests.

Reload VSCodium and verify CPT in Extensions. Only trust a workspace you control. Neovim loads its integration at launch. Test with the [quick start](../README.md#quick-start).

[Back to CPT](../README.md)
