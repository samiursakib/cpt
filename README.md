# CPT · Competitive Programming Toolkit

Create a problem, paste test cases and run your solution from VSCodium, Neovim or the terminal. Each problem has a single source file, `input.txt` and `output.txt`.

[Quick start](#quick-start) · [Usage guide](#usage-guide) · [Input and output](#input-and-output) · [Shortcuts](#shortcuts) · [Guides](#guides) · [Troubleshooting](docs/troubleshooting.md)

![VSCodium with the JavaScript solution on the left, matrix inputs above results on the right](docs/workspace.png)

## Quick start

Already installed? Skip straight to the commands below. For a fresh Linux installation, see [requirements and installation](docs/installation.md). CPT uses Python 3 and the runtime for your chosen language. The example uses Node.js.

```sh
cd /mnt/extra/cp-problems
cpt --leetcode --js matrix-search
```

**Creation opens VSCodium automatically.** Leave the generated matrix search in `main.js` unchanged. Paste the following into `input.txt`.

```text
[[1,2],[3,4]]
3

[[10,20],[30,40]]
5
```

Press **Ctrl+Alt+Enter** or **F6** in any pane. The editor saves the solution and input. Look in `output.txt` for these results.

```text
Case 1: true
Case 2: false
```

Already created it? Use `cpt --open matrix-search`. For a terminal run, save the files first, run `cpt --run matrix-search` and read `javascript/leetcode/matrix-search/output.txt`. The CLI sends diagnostics to the terminal.

## Usage guide

```text
cpt (--codechef | --leetcode) LANGUAGE NAME [EDITOR]
cpt --misc LANGUAGE (--stdin | --function) NAME [EDITOR]
cpt --open [LANGUAGE] [NAME-OR-DIRECTORY] [--vscode | --nvim]
cpt --run [LANGUAGE] NAME-OR-DIRECTORY
cpt --doctor | --help | --version
```

### Create a problem

Always supply one platform, one language and a name. Only `--misc` takes a style flag, and it requires one. Choose by the interface the judge provides.

| Platform | Use when | Example |
|---|---|---|
| `--codechef` | You submit a full program reading standard input | `cpt --codechef --js array-sum` |
| `--leetcode` | You submit a function or method | `cpt --leetcode --ts two-sum` |
| `--misc --stdin` | An assessment expects plain text input and output | `cpt --misc --go --stdin hackerrank/sums` |
| `--misc --function` | An assessment supplies a function signature | `cpt --misc --py --function testdome/filter-products` |

The problem name sets the folder name. Every function template starts with the same matrix search example. Replace it with your solution.

| Language and helper guide | Flag | Solution | Runtime |
|---|---|---|---|
| [JavaScript](docs/languages/javascript.md) | `--js` | `main.js` | Node.js |
| [TypeScript](docs/languages/typescript.md) | `--ts` | `main.ts` | Node.js with type stripping |
| [Go](docs/languages/go.md) | `--go` | `main.go` | Go |
| [Python](docs/languages/python.md) | `--py` | `main.py` | Python 3 |
| [Rust](docs/languages/rust.md) | `--rs` | `main.rs` | rustc or Cargo |

| Editor choice | Behavior |
|---|---|
| Omit the flag or use `--vscode` | Launch `codium` if available, otherwise `code`. Automatic layout needs the CPT extension. |
| `--nvim` | Launch Neovim with the CPT splits and buffer mappings. |
| `--no-open` | Create files only. Available during creation. |

### Where files go

From a directory named `cp-problems`, use the short name. CPT adds the language and platform directories. These are examples of generated paths.

```text
cp-problems/
├── javascript/codechef/array-sum/
│   ├── main.js
│   ├── input.txt
│   └── output.txt
├── typescript/leetcode/two-sum/
├── go/misc/hackerrank/sums/
├── python/misc/testdome/filter-products/
└── rust/
    ├── codechef/src/bin/chef-bakes/
    ├── leetcode/src/bin/matrix-search/
    └── misc/practice/sums/
```

Elsewhere, CPT creates the requested path under your current directory. Spaces and underscores become hyphens, and letters become lowercase. Use relative names like `company/round-1`. Existing folders are protected.

### Open, browse and run

Run these from the repository root. Each example assumes the corresponding problem already exists.

```sh
cpt --open                         # Browse all complete problems
cpt --open --rs --nvim             # Browse Rust problems in Neovim
cpt --open two-sum                 # Open by name
cpt --open --ts two-sum            # Narrow by language
cpt --open testdome/filter-products
cpt --run two-sum                  # Execute without opening an editor
cpt --run --ts two-sum
cpt --run typescript/leetcode/two-sum
```

For duplicate names, type to filter in `fzf`, use arrow keys and press Enter. Esc cancels. The fallback menu accepts a number or `q`. Scripts should supply an unambiguous path. Inside any problem folder use `cpt --open .` or `cpt --run .`.

Use `cpt --help` (`-h`) for syntax, `cpt --version` (`-v`) for the CLI version and `cpt --doctor` to locate tools and check the extension directory. [More usage examples](docs/usage.md)

## Input and output

**Standard input** accepts the judge’s raw sample. Parse the test count only when the problem supplies one. Print exactly the requested output. [Array sum walkthrough](docs/examples/codechef.md)

**Function mode** takes one JSON value per argument, with a blank line between cases. A nested array is one argument. Keep the first-line `CPT JSON` marker and local runner. The CLI prepares the input for that runner. [Input formats](docs/input-output.md) · [Two Sum and matrix search](docs/examples/leetcode.md)

**Before submitting**, remove debugging calls and copy the code expected by the judge. [Submission checklist](docs/submission-guide.md)

## Shortcuts

| Action | VSCodium | Neovim |
|---|---|---|
| Run or rerun from diagnostics | Ctrl+Alt+Enter or F6 | Ctrl+Alt+Enter or F6 |
| Toggle CPT diagnostics | F7 | F7 |
| Close focused diagnostics | Esc | Esc or q in normal mode |
| Run without shortcut | Command Palette → CPT: Run Solution | `:CptRun` |

Debug logs preserve editor focus. Failures focus diagnostics and leave the last successful output intact. **Check the run status before trusting old output.** A quiet successful run hides CPT diagnostics. The status indicator includes compilation and execution time.

## Guides

| Goal | Read |
|---|---|
| Set up a machine | [Installation](docs/installation.md) · [Editor integration](docs/editor-integration.md) · [Keyboard shortcuts](docs/keyboard-shortcuts.md) |
| Practice or take an assessment | [Usage](docs/usage.md) · [Input and output](docs/input-output.md) · [Assessment examples](docs/examples/miscellaneous.md) |
| Investigate a failure | [Debugging](docs/debugging.md) · [Troubleshooting](docs/troubleshooting.md) · [FAQ and limitations](docs/faq.md) |
| Change or test CPT | [Customization](docs/customization.md) · [Architecture and locations](docs/architecture.md) · [Testing](docs/testing.md) |
| Maintain an installation | [Migration and backups](docs/migration.md) · [Updates and removal](docs/maintenance.md) · [Changelog](CHANGELOG.md) |

## Contributing and roadmap

For a change, include a reproducing command, sample input and expected output. Run both smoke suites and document editor-specific checks. Keep personal assessment data out of examples.

Possible future work includes expected-output comparison, floating-point tolerances, execution limits and memory reporting. These are ideas for future releases.

## License

No license has been selected.
