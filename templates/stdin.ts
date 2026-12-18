const raw = require('node:fs').readFileSync(0,'utf8')
let pos=0
function next(){
    const match=/\S+/y
    while(pos<raw.length && /\s/.test(raw[pos])) pos++
    match.lastIndex=pos
    const token=match.exec(raw)
    if(!token) throw Error('Unexpected EOF')
    pos=match.lastIndex
    return token[0]
}
function line(){
    let end=raw.indexOf('\n',pos)
    if(end<0) end=raw.length
    const s=raw.slice(pos,end).replace(/\r$/,'')
    pos=end+1
    return s
}
const int=()=>Number(next()), bigInt=()=>BigInt(next())
const ints=(n:number)=>Array.from({length:n},int)
const matrix=(n:number,m:number)=>Array.from({length:n},()=>ints(m))
const debug=console.error
function solve(){
    // Write solution here
}
solve()
