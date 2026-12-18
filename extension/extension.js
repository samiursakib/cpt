const v=require('vscode'),fs=require('fs'),path=require('path'),os=require('os')
const file=()=>v.window.activeTextEditor?.document.uri.fsPath
function problem(f){
 if(!f || !/^(main\.(js|ts|go|py|rs)|input\.txt|output\.txt)$/.test(path.basename(f)))return
 const dir=path.dirname(f)
 const files=['js','ts','go','py','rs'].map(x=>path.join(dir,'main.'+x)).filter(x=>fs.existsSync(x))
 files.push(path.join(dir,'input.txt'),path.join(dir,'output.txt'))
 if(files.length===3 && files.every(x=>fs.existsSync(x)))return files
}
let arranging=false,busy=false
async function layout(files){
 if(!files||arranging)return
 arranging=true
 try{
  await v.commands.executeCommand('vscode.setEditorLayout',{orientation:0,groups:[{size:.65},{size:.35,groups:[{size:.5},{size:.5}]}]})
  for(const i of [1,2,0])await v.window.showTextDocument(v.Uri.file(files[i]),{viewColumn:i+1,preview:false})
 }finally{arranging=false}
}
function check(){
 const files=problem(file())
 v.commands.executeCommand('setContext','cpt.problem',!!files)
 if(!files||arranging)return
 const marker=path.join(os.homedir(),'.local/share/cpt/state',require('crypto').createHash('sha256').update(files[0]).digest('hex'))
 if(fs.existsSync(marker)){
  const age=Date.now()-Number(fs.readFileSync(marker,'utf8'))*1000
  fs.unlinkSync(marker)
  if(age<60000)layout(files).catch(e=>v.window.showErrorMessage(e.message))
 }
}
exports.activate=ctx=>{
 const log=v.window.createOutputChannel('CPT Diagnostics')
 let origin, owner, opened=false
 function remember(){
  const editor=v.window.activeTextEditor
  if(problem(file())) origin=editor
  return origin
 }
 function restore(){
  if(!origin || !v.window.visibleTextEditors.includes(origin))return
  return v.window.showTextDocument(origin.document,{viewColumn:origin.viewColumn,preview:false})
 }
 function hide(){
  log.hide()
  opened=false
 }
 function show(focus){
  opened=true
  log.show(!focus)
 }
 async function close(){
  hide()
  await restore()
 }
 async function run(fromLog){
  if(!fromLog&&!problem(file()))return
  const editor=fromLog?origin:remember()
  const files=problem(editor?.document.uri.fsPath)
  if(!files||!v.workspace.isTrusted)return
  if(busy){
   v.window.setStatusBarMessage('CPT is already running',1500)
   return
  }
  const started=Date.now()
  const label=path.basename(path.dirname(files[0]))
  const progress=v.window.setStatusBarMessage('$(sync~spin) CPT running '+label)
  let result='Failed'
  busy=true
  try{
   if(fromLog)await restore()
   for(const doc of v.workspace.textDocuments){
    if(!doc.isDirty||!files.includes(doc.uri.fsPath))continue
    if(doc.uri.fsPath===files[2]||!await doc.save())throw Error('Resolve unsaved edits before running.')
   }
   owner=files[0]
   log.clear()
   let seen=false,ended=true
   const append=s=>{
    if(!s)return
    if(!seen)show(false)
    seen=true
    ended=s.endsWith('\n')
    log.append(s)
   }
   const status=await new Promise(resolve=>{
    const child=require('child_process').spawn(path.join(os.homedir(),'.local/bin/cpt'),['--run',path.dirname(files[0])])
    child.stderr.setEncoding('utf8').on('data',append)
    child.stdout.resume()
    child.on('error',e=>append(e.message))
    child.on('close',(code,signal)=>resolve(code??signal??1))
   })
   if(status!==0){
    log.append((ended?'':'\n')+'Exit '+status+'\n')
    show(true)
   }else{
    result='Finished'
    if(!seen && opened)hide()
   }
  }catch(e){v.window.showErrorMessage(e.message)}finally{
   busy=false
   progress.dispose()
   v.window.setStatusBarMessage('CPT '+result+' '+label+' ('+((Date.now()-started)/1000).toFixed(2)+'s)',5000)
  }
 }
 const command=(name,fn)=>v.commands.registerCommand('cpt.'+name,fn)
 ctx.subscriptions.push(log,v.window.onDidChangeActiveTextEditor(check),
  command('layout',()=>layout(problem(file()))),
  command('run',()=>run(false)),
  command('rerun',()=>run(true)),
  command('showDiagnostics',()=>{
   if(!problem(file()))return
   const editor=remember()
   if(!busy && owner!==problem(editor.document.uri.fsPath)[0])log.clear()
   show(true)
  }),
  command('hideDiagnostics',()=>{remember();return close()}),
  command('closeDiagnostics',close))
 check()
}
