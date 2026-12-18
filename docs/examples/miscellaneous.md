# Assessment examples

## Python · filter products

Run `cpt --misc --py --function testdome/filter-products`. Replace the sample solution in main.py.

```python
def solution(products, limit):
    return [p["name"] for p in products if p["price"] <= limit]
```

```text
[{"name":"Pen","price":5},{"name":"Book","price":20}]
10
```

F6 produces `Case 1: ["Pen"]`. Add `debug(limit)` before the return for tracing. Copy only the function into the assessment stub.

## Go · sum pairs

Run `cpt --misc --go --stdin hackerrank/sums`. Replace the placeholder inside main, preserving the deferred flush.

```go
for t := read[int](); t > 0; t-- {
    a, b := read[int](), read[int]()
    debug(a, b)
    fmt.Fprintln(out, a+b)
}
```

```text
2
10 32
-5 2
```

F6 produces `42` and `-3` on separate lines. Remove the debug call for a complete-program submission. If a platform provides a function stub, choose its required signature instead.

[Back to CPT](../../README.md)
