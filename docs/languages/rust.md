# Rust

[Standard input](../../templates/stdin.rs) · [Function](../../templates/function.rs)

In main use `let n = read!(usize);` and `let a: Vec<_> = (0..n).map(|_| read!(i64)).collect();`. Print with `println!("{:?}", a);` and trace with `dbg!(&a);`. Use `raw.lines()` for line-based problems. The read macro expects a valid next token.

Keep `// CPT JSON offline` as the first line. The runner infers each read type from the function signature. For `fn solution(x: i64) -> i64 { x * 2 }` change the call to `let result = solution(read(&mut args));`. Each argument needs one read.

The offline reader handles scalar numbers, booleans, String, char, Vec, Option and string-keyed HashMap with supported values. Results use Rust Debug formatting. Objects with mixed field types require manual adaptation. Copy the solution into the required judge signature. [Matrix search](../examples/leetcode.md)

The current offline function runner uses rustc. Standard-input problems in a Cargo package’s src/bin use Cargo. Legacy file-based solutions run from temporary copies. Older serde_json templates may need cached dependencies or network access.

[Back to CPT](../../README.md)
