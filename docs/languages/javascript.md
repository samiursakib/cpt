# JavaScript

[Standard input](../../templates/stdin.js) · [Function](../../templates/function.js)

`next()` returns a token. `int()` converts with Number and also accepts decimal tokens. `bigInt()` reads an exact integer. `ints(n)` and `matrix(rows, cols)` read numbers. `line()` returns the unconsumed part of the current line, possibly empty after the last token. Use `Array.from(next())` for characters. Read until EOF with `while (/\S/.test(raw.slice(pos)))` for small inputs or iterate over lines directly.

For two integers, put `console.log(int() + int())` inside solve. For function mode replace the sample with `function solution(a,b) { return a+b }`. Use `debug(a,b)` for traces.

Convert large JSON inputs from quoted decimal strings with BigInt and return decimal strings for JSON serialization. [Array sum](../examples/codechef.md) · [Submission](../submission-guide.md)

[Back to CPT](../../README.md)
