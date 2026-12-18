// CPT JSON
// Submission
function solution(matrix, target) {
    return matrix.some(row => row.includes(target))
}
// Local runner
const debug=console.error
const lines=require('node:fs').readFileSync(0,'utf8').trim()
if(lines) lines.split('\n').forEach((line,i)=>{
    const args=JSON.parse(line)
    const result=solution(...args)
    console.log('Case '+(i+1)+': '+JSON.stringify(result))
})
