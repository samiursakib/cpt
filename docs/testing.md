# Verification

From the source directory with all five toolchains installed, run:

```sh
python3 smoke.py
python3 smoke.py --repo
```

Each suite creates temporary problems covering five languages times four creation styles. Expect `20/20 passed` twice. One suite uses a normal directory and the other a temporary cp-problems root. Standard input adds two integers. Function tests search nested arrays and check two results. These suites exercise the source CLI. They do not launch editors.

## Interactive regression checklist

1. Run the [quick start](../README.md#quick-start) in a fresh folder. Check focus and layout. Change input without saving and run from each pane.
2. Add `debug(target)` inside the JavaScript solution. Verify stderr appears separately and the cursor stays in the editor. Toggle twice with F7, then press Esc.
3. Temporarily throw an error. Check focus, previous output and rerun from the log. Repeat with invalid syntax. Restore the solution, remove traces and check automatic hiding.
4. Reopen with `cpt --open matrix-search --nvim`. Repeat using both shortcuts. Verify q closes focused diagnostics and the status line returns after five seconds.
5. Create a second language with the same name. Check selection and cancellation. Run by path to confirm only the chosen output changes.
6. Try the [stdin example](examples/codechef.md). Confirm the output has no case labels. Test an existing Cargo project separately before migration.

[Back to CPT](../README.md)
