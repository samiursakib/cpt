# Function exercises

## TypeScript · Two Sum

Run `cpt --leetcode --ts two-sum`. Replace only the sample function.

```ts
function solution(nums: number[], target: number): number[] {
    const seen = new Map<number, number>()
    for (let i = 0; i < nums.length; i++) {
        const j = seen.get(target - nums[i])
        if (j !== undefined) return [j, i]
        seen.set(nums[i], i)
    }
    return []
}
```

```text
[2,7,11,15]
9

[3,3]
6
```

Press F6. Expect `Case 1: [0,1]` and `Case 2: [0,1]`. Trace `debug(i, target)` inside the loop if needed. Rename the submitted function to match the judge.

## Rust · matrix search

Run `cpt --leetcode --rs matrix-search`. The [generated Rust function](../../templates/function.rs) already checks whether a matrix contains the target. Keep the runner and paste these cases.

```text
[[1,2],[3,4]]
4

[[1],[2]]
9
```

Press F6. Expect `Case 1: true` and `Case 2: false`. Inspect `dbg!(&matrix);` before the search. For submission copy only the adapted solution method.

## JavaScript · in-place sorting

Run `cpt --leetcode --js sort-in-place`. Replace the sample function with the following.

```js
function solution(nums) {
    nums.sort((a, b) => a - b)
}
```

In the local runner replace `const result=solution(...args)` with these lines.

```js
solution(...args)
const result = args[0]
```

Enter `[2,0,1]` in input.txt. F6 should produce `Case 1: [0,1,2]`. Use `debug(nums)` to inspect mutations. Submit only the function if the problem permits built-in sorting.

[Back to CPT](../../README.md)
