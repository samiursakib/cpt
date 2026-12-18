# TypeScript

[Standard input](../../templates/stdin.ts) · [Function](../../templates/function.ts)

The helpers match [JavaScript](javascript.md). For stdin use `const a: number[] = ints(int())` followed by `console.log(a.length)`. For functions use `function solution(a: number, b: number): number { return a+b }`. Trace values with `debug(a,b)`.

Node strips erasable types. It does not type-check the input at runtime. Keep the runner’s `Parameters<typeof solution>` reference synchronized with your function name. Check Node support if syntax such as enums fails. Copy the typed function into the judge’s signature. [Two Sum](../examples/leetcode.md)

[Back to CPT](../../README.md)
