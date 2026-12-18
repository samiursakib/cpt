// CPT JSON
// Submission
function solution(matrix: number[][], target: number) {
    return matrix.some(row => row.includes(target))
}
// Local runner
const debug=console.error
const lines=require('node:fs').readFileSync(0,'utf8').trim()
if(lines) lines.split('\n').forEach((line:string,i:number)=>{
    const args: Parameters<typeof solution>=JSON.parse(line)
    const result=solution(...args)
    console.log('Case '+(i+1)+': '+JSON.stringify(result))
})
