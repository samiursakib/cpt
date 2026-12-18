# Debugging

| Language | Diagnostic call | Normal result in standard input mode |
|---|---|---|
| JavaScript / TypeScript | `debug("target", target)` | `console.log(answer)` |
| Python | `debug("target", target)` | `print(answer)` |
| Go | `debug("target", target)` | `fmt.Fprintln(out, answer)` |
| Rust | `dbg!(&target)` | `println!("{}", answer)` |

Function templates serialize return values. Extra stdout writes mix with results. Use stderr for traces and remove debug calls before submitting.

| Event | Expected behavior |
|---|---|
| Successful run without stderr | CPT hides its diagnostics and publishes the new output. |
| Successful run with stderr | Logs appear without taking editor focus. Compiler warnings also count. |
| Failure | Diagnostics receive focus. The previous successful output remains. |
| Manual hide | F7 can reopen the current log before the next run clears it. |

Rerun using F6 or Ctrl+Alt+Enter inside diagnostics. Esc returns to the originating pane. Neovim also accepts q. VSCodium keeps the shared panel height. Neovim uses about a quarter of the window.

The running indicator is in the VSCodium status bar or the Neovim solution status line. The result stays for five seconds. Elapsed time includes startup, compilation and local testing. It cannot predict judge execution time.

[Back to CPT](../README.md)
