// CPT JSON offline
fn solution(matrix: Vec<Vec<i64>>, target: i64) -> bool {
    matrix.iter().flatten().any(|&x| x == target)
}
// Local runner. Adjust the call for a different number of arguments.
fn main() {
    for (i, line) in std::io::stdin().lines().enumerate() {
        let line = line.unwrap();
        let mut args = line.split_whitespace().peekable();
        take(&mut args, 'A');
        let result = solution(read(&mut args), read(&mut args));
        assert!(args.next().is_none(), "extra arguments in case {}", i + 1);
        println!("Case {}: {:?}", i + 1, result);
    }
}
type Tokens<'a> = std::iter::Peekable<std::str::SplitWhitespace<'a>>;
fn take<'a>(t: &mut Tokens<'a>, tag: char) -> &'a str {
    t.next()
        .expect("missing value")
        .strip_prefix(tag)
        .expect("unexpected input type")
}
trait Decode {
    fn get(t: &mut Tokens) -> Self;
}
fn read<T: Decode>(t: &mut Tokens) -> T {
    T::get(t)
}
macro_rules! scalar { ($($n:ty),*)=>{$(impl Decode for $n {
    fn get(t:&mut Tokens)->Self {take(t,'V').parse().expect("invalid scalar")}
})*} }
scalar!(i8, i16, i32, i64, i128, isize, u8, u16, u32, u64, u128, usize, f32, f64, bool);
impl Decode for String {
    fn get(t: &mut Tokens) -> Self {
        let s = take(t, 'S');
        String::from_utf8(
            (0..s.len())
                .step_by(2)
                .map(|i| u8::from_str_radix(&s[i..i + 2], 16).unwrap())
                .collect(),
        )
        .unwrap()
    }
}
impl Decode for char {
    fn get(t: &mut Tokens) -> Self {
        String::get(t).parse().unwrap()
    }
}
impl<T: Decode> Decode for Vec<T> {
    fn get(t: &mut Tokens) -> Self {
        (0..take(t, 'A').parse::<usize>().unwrap())
            .map(|_| read(t))
            .collect()
    }
}
impl<T: Decode> Decode for Option<T> {
    fn get(t: &mut Tokens) -> Self {
        if t.peek() == Some(&"N") {
            t.next();
            None
        } else {
            Some(read(t))
        }
    }
}
impl<T: Decode> Decode for std::collections::HashMap<String, T> {
    fn get(t: &mut Tokens) -> Self {
        (0..take(t, 'M').parse::<usize>().unwrap())
            .map(|_| (read(t), read(t)))
            .collect()
    }
}
