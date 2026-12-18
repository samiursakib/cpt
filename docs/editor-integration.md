# Editor integration

CPT requests a 65% solution pane on the left and two stacked panes on the right. The input sits above the output. The solution receives initial focus. Opening another problem may leave older tabs in the same groups.

## VSCodium

The CLI requests window reuse and opens the nearest cp-problems workspace or the problem itself. The extension checks for a recent opening request. Use the Command Palette command **CPT: Open Problem Layout** from a problem file if the active editor did not change. Save unrelated work before rearranging groups.

The installer targets VSCodium. If using Microsoft VS Code, install the local [extension](../extension/package.json) separately in its extensions directory. The CLI prefers codium when both launchers exist. GUI processes need access to language tools on PATH.

## Neovim

`cpt --open . --nvim` loads the normal user configuration and applies the CPT layout. Opening the file directly in a separate Neovim process skips this step. Output is read-only in the CPT split. Reopen a CPT session after changing its Lua integration.

Both editors save solution and input before a run. Leave output edits to CPT. VSCodium refuses to overwrite unsaved output edits. [Diagnostics](debugging.md) explains focusing, rerunning and timing.

[Back to CPT](../README.md)
