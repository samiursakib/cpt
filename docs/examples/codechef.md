# JavaScript · sum each array

Run `cpt --codechef --js array-sum`. Replace only solve in main.js. Keep its invocation.

```js
function solve() {
    let t = int()
    while (t--) {
        const values = ints(int())
        debug("Array", values)
        console.log(values.reduce((a, b) => a + b, 0))
    }
}
```

## input.txt

```text
3
5
1 2 3 4 5
3
10 20 30
4
-1 -2 -3 -4
```

## output.txt

```text
15
60
-10
```

Press F6. Verify the arrays appear only in diagnostics. Remove the debug call and submit the complete stdin program.

[Back to CPT](../../README.md)
