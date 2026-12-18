# Keyboard reference

| Task | VSCodium | Neovim |
|---|---|---|
| Run from a CPT pane or focused diagnostics | Ctrl+Alt+Enter or F6 | Ctrl+Alt+Enter or F6 |
| Show or hide diagnostics | F7 | F7 |
| Return from diagnostics | Esc | Esc or q in normal mode |
| Select solution, input or output | Ctrl+1, Ctrl+2, Ctrl+3 with the default layout | Ctrl+w then h, j, k or l to move left, down, up or right |
| Run manually | Command Palette → CPT: Run Solution | `:CptRun` |

Neovim installs buffer-local shortcuts in normal and insert modes. Some terminals encode Ctrl+Alt+Enter as Escape followed by CR or LF. CPT accepts both. Alt+Enter can therefore trigger a run in those terminals. Use F6 if the terminal intercepts modified Enter.

[Back to CPT](../README.md)
