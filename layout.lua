local source=vim.api.nvim_get_current_win()
local dir=vim.fn.expand('%:p:h')
vim.cmd('rightbelow vsplit '..vim.fn.fnameescape(dir..'/input.txt'))
local input=vim.api.nvim_get_current_win()
vim.cmd('belowright split '..vim.fn.fnameescape(dir..'/output.txt'))
local output=vim.api.nvim_get_current_buf()
vim.bo.autoread=true
vim.bo.modifiable=false
vim.api.nvim_set_current_win(source)
vim.api.nvim_win_set_width(source,math.floor(vim.o.columns*.65))
local api = vim.api
local log = api.nvim_create_buf(false,true)
vim.bo[log].bufhidden='hide'
vim.bo[log].modifiable=false
vim.bo[log].readonly=true
local origin=source
local running=false
-- Limit the temporary indicator to the solution split.
local generation,previous,shown=0,nil,nil
local label=vim.fn.fnamemodify(dir,':t'):gsub('%%','%%%%')
local function status(text)
 if not api.nvim_win_is_valid(source) then return end
 local current=vim.wo[source].statusline
 if current~=shown then previous=current end
 shown=' '..text
 vim.wo[source].statusline=shown
 vim.cmd('redrawstatus')
end
local function start_indicator()
 generation=generation+1
 local id=generation
 local started=vim.uv.hrtime()
 local frames={'⠋','⠙','⠹','⠸','⠼','⠴','⠦','⠧','⠇','⠏'}
 local frame=1
 local function tick()
  if generation~=id or not running or not api.nvim_win_is_valid(source) then return end
  status(frames[frame]..' CPT running '..label)
  frame=frame % #frames+1
  vim.defer_fn(tick,100)
 end
 tick()
 return function(code)
  local elapsed=(vim.uv.hrtime()-started)/1e9
  status('CPT '..(code==0 and 'Finished' or 'Failed')..' '..label..string.format(' (%.2fs)',elapsed))
  vim.defer_fn(function()
   if generation~=id then return end
   if api.nvim_win_is_valid(source) and vim.wo[source].statusline==shown then
    vim.wo[source].statusline=previous
    vim.cmd('redrawstatus')
   end
   previous,shown=nil,nil
  end,5000)
 end
end
local function logwin()
 return vim.fn.bufwinid(log)
end
local function hide()
 local w=logwin()
 if w==-1 then return end
 if w==api.nvim_get_current_win() and api.nvim_win_is_valid(origin) then
  api.nvim_set_current_win(origin)
 end
 api.nvim_win_close(w,true)
end
local function reveal(focus)
 local w=logwin()
 if w==-1 then
  local height=math.max(1,math.floor(vim.o.lines/4))
  w=api.nvim_open_win(log,false,{split='below',win=-1,height=height})
  vim.wo[w].statusline=' CPT Diagnostics'
  vim.wo[w].number=false
  vim.wo[w].relativenumber=false
 end
 if focus then
  vim.cmd('stopinsert')
  api.nvim_set_current_win(w)
 end
end
local function toggle()
 if logwin()~=-1 then hide();return end
 origin=api.nvim_get_current_win()
 reveal(true)
end
local function write(first,lines)
 vim.bo[log].readonly=false
 vim.bo[log].modifiable=true
 api.nvim_buf_set_lines(log,first,-1,false,lines)
 vim.bo[log].modified=false
 vim.bo[log].modifiable=false
 vim.bo[log].readonly=true
end
local function run()
 if running then return end
 if api.nvim_get_current_buf()~=log then origin=api.nvim_get_current_win() end
 for _,w in ipairs({source,input}) do
  if api.nvim_win_is_valid(w) then api.nvim_win_call(w,function() vim.cmd('update') end) end
 end
 hide()
 write(0,{''})
 running=true
 local complete=start_indicator()
 local seen,partial=false,false
 local function append(_,lines)
  if not lines or (#lines==1 and lines[1]=='') then return end
  local first=seen and api.nvim_buf_line_count(log) or 0
  if partial then
   first=first-1
   lines[1]=api.nvim_buf_get_lines(log,first,-1,false)[1]..lines[1]
  end
  partial=lines[#lines]~=''
  if not partial then table.remove(lines) end
  write(first,lines)
  if not seen then reveal(false) end
  seen=true
 end
 local function finish(_,code)
  running=false
  complete(code)
  if api.nvim_buf_is_valid(output) then vim.cmd('checktime '..output) end
  if code~=0 then
   partial=false; append(nil,{'Exit '..code,''})
   reveal(true)
  elseif not seen then hide() end
 end
 local job=vim.fn.jobstart({vim.fn.expand('~/.local/bin/cpt'),'--run',dir},{
  on_stderr=append,on_exit=finish})
 if job<=0 then append(nil,{'Cannot start cpt',''});finish(nil,job) end
end
for _,buf in ipairs({api.nvim_win_get_buf(source),api.nvim_win_get_buf(input),output,log}) do
 -- Legacy terminals can omit Ctrl or encode modified Enter as a line feed.
 for _,key in ipairs({'<C-M-CR>','<M-CR>','<M-C-J>','<F6>'}) do
  vim.keymap.set({'n','i'},key,run,{buffer=buf,desc='CPT: Run solution'})
 end
 vim.keymap.set({'n','i'},'<F7>',toggle,{buffer=buf,desc='CPT: Toggle diagnostics'})
 api.nvim_buf_create_user_command(buf,'CptRun',run,{})
end
for _,key in ipairs({'q','<Esc>'}) do
 vim.keymap.set('n',key,hide,{buffer=log,desc='CPT: Close diagnostics'})
end
