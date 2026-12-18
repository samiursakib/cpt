# Go

[Standard input](../../templates/stdin.go) · [Function](../../templates/function.go)

Use `read[int]()`, `read[int64]()`, `read[float64]()` or `read[string]()` for whitespace-delimited values. `vec[int](n)` reads a slice. Loop over rows for a matrix. Use `in.ReadString('\n')` for whole lines, accounting for a leftover newline after scanning. For input until EOF check the error from `fmt.Fscan` directly.

Print a sum with `fmt.Fprintln(out, read[int]()+read[int]())`. Keep the deferred buffer flush. Use `debug(a,b)` for diagnostics.

For function mode try `func solution(a,b int) int { return a+b }`. Reflection decodes the declared types, checks arity and serializes the first return value. A void function requires changing the result selection. Update `reflect.ValueOf(solution)` when renaming. Submit only the required function and dependencies. [Multiple cases](../examples/miscellaneous.md)

[Back to CPT](../../README.md)
