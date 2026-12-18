use std::io::{self,Read};
fn main(){
    let mut raw=String::new();
    io::stdin().read_to_string(&mut raw).unwrap();
    let mut tokens=raw.split_whitespace();
    macro_rules! read { ($t:ty)=>{tokens.next().unwrap().parse::<$t>().unwrap()} }
    // let n = read!(usize);
    // let a: Vec<_> = (0..n).map(|_| read!(i64)).collect();
}
