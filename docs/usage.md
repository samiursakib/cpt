# Usage beyond the quick start

## Practice outside the repository

```sh
practice=$(mktemp -d)
cd "$practice"
cpt --misc --py --function company/round-1 --no-open
cpt --open company/round-1 --nvim
```

After saving, run `cpt --run company/round-1` from the practice directory or `cpt --run .` inside the problem. Repository-wide browsing requires the current directory to be named `cp-problems`.

## Finding problems

From the repository root, `cpt --open` lists complete problems and `cpt --open --go` filters by language. If both Go and Python have `round-1`, try `cpt --run --go round-1`. If the same language has duplicates, use the picker or a directory such as `go/misc/company/round-1`. An existing directory gets priority over a name search. Hidden folders and build targets are skipped during discovery.

## Validation

Each creation path component must begin with an ASCII letter or digit after normalization. Subsequent characters may also include hyphens. Quote names containing spaces. For instance, `"Round 1/Array_Sum"` becomes `round-1/array-sum`. Absolute creation paths and parent traversal fail.

`cpt --leetcode --js` lacks a name. `cpt --misc --js sample` lacks a style. `cpt --codechef --py --stdin sample` supplies a redundant style. All three fail before creation. Only creation accepts `--no-open`. Run mode requires a name or directory and accepts no editor option.

[Back to CPT](../README.md)
