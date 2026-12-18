# Python

[Standard input](../../templates/stdin.py) · [Function](../../templates/function.py)

Use `next(reader)`, `read_int()`, `float(next(reader))`, `ints(n)` and `matrix(n,m)`. Iterate over reader for remaining tokens. For text with spaces, use `sys.stdin.readline()` from the start instead of mixing it with a partially consumed token generator.

Inside solve, `print(sum(ints(read_int())))` handles a length followed by integers. Use `debug(values)` for stderr. In function mode `def solution(a, b): return a + b` receives JSON values as positional arguments. Convert sets or custom objects to serializable values. Copy the function into the required class when applicable and adapt the self parameter. [Filtering objects](../examples/miscellaneous.md)

[Back to CPT](../../README.md)
