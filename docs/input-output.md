# Preparing test cases

## Standard input

Copy the sample exactly. The template calls the entry point once. Read a test count only if specified. For EOF-driven Python input use `for token in reader:`. For whole lines use `for line in sys.stdin:` from the beginning. Token readers can consume part of a line in advance.

## Function arguments

Each row below represents one argument. Use separate lines for additional arguments and a blank line before the next case. A blank line inside a JSON array or object stays inside that value.

| Type | Example |
|---|---|
| Integer or decimal | `-42` or `3.14` |
| Large integer for JS conversion | `"9007199254740993"` |
| String, character or empty string | `"hello world"`, `"a"`, `""` |
| Boolean or null | `true`, `false`, `null` |
| Empty or populated array | `[]`, `[1,2,3]` |
| Matrix or deeper array | `[[1,2],[3,4]]`, `[[[1]],[[2]]]` |
| Character grid | `[[".","#"],["#","."]]` |
| Object | `{"name":"Ada","score":4}` |
| Array of objects | `[{"id":1},{"id":2}]` |

For `solution(matrix, target)` these are two valid cases.

```text
[
  [1, 2],
  [3, 4]
]
4

[[8,9]]
0
```

Do not paste labels like `target =`, trailing commas or single-quoted strings. `[]` passes one empty array. Empty blocks are ignored, so zero-argument calls require a custom local invocation. Use types supported by your selected runner.

## Adapting a signature

Change the sample function and its invocation if you change its name. JS, TS and Python spread arguments. Go checks the parameter count and decodes each argument into a declared type. Rust needs one `read(&mut args)` per argument.

For linked lists, convert an array into nodes before invoking the solution. For trees, agree on a traversal and null markers. Graph problems need a specific edge or adjacency representation. For stateful classes, construct an instance per case and replay method calls locally. These conversions are problem-specific. See [in-place arrays](examples/leetcode.md).

[Back to CPT](../README.md)
