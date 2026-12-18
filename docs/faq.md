# FAQ and limitations

**Why is there no style flag on LeetCode or CodeChef?** LeetCode selects a function. CodeChef selects stdin. Misc requires an explicit choice.

**Does a problem name download its statement or signature?** No. It determines the directory name. Adapt the local example yourself.

**Can I work outside cp-problems without an editor?** Yes. Create with `--no-open` and run with `cpt --run ./problem-name`. Without fzf, interactive selection uses numbers.

**Can I reuse an old solution?** Supply its directory with one supported main file plus input.txt and output.txt. A function template needs its local harness. Preserve any custom build steps separately.

**How do I pass a matrix and another argument?** Enter the entire matrix as one JSON value followed by the next argument on a new line. See [input examples](input-output.md).

**Can I compare expected answers automatically?** CPT records results. Compare them yourself. Timing includes compilation. The CLI has no built-in timeout or memory limit.

**What needs manual adaptation?** In-place functions, custom nodes, classes, optional arguments, object conversion and output formatting. JS numbers can lose integer precision. Go expects a return value. Rust supports a defined set of types and uses Debug output. See [language guides](../README.md#create-a-problem).

**Can I update templates without losing solutions?** Yes. Template changes affect future files. The installer refuses existing destinations. Explicit migration moves directories and a successful run replaces output.txt.

[Back to CPT](../README.md)
