from pathlib import Path
import subprocess,tempfile,sys
cli=Path(__file__).resolve().parent/'cpt'
def run(*args):
    subprocess.run([cli,*args],check=True,cwd=d)
with tempfile.TemporaryDirectory() as tmp:
    repo="--repo" in sys.argv
    d=Path(tmp)/"cp-problems" if repo else Path(tmp)
    d.mkdir(exist_ok=True)
    for lang,find,code in [
        ('js','// Write solution here','console.log(int()+int())'),
        ('ts','// Write solution here','console.log(int()+int())'),
        ('py','pass','print(read_int()+read_int())'),
        ('go','// Write solution here','fmt.Fprintln(out,read[int]()+read[int]())'),
        ('rs','// let n = read!(usize);','println!("{}",read!(i64)+read!(i64));')]:
        for platform,style in [('codechef','stdin'),('leetcode','function'),('misc','stdin'),('misc','function')]:
            name=lang+'-'+platform+'-'+style
            flags=['--'+style] if platform=='misc' else []
            run('--'+platform,'--'+lang,*flags,name,'--no-open')
            base=d
            if repo:
                base=d/dict(js='javascript',ts='typescript',py='python',rs='rust',go='go')[lang]/platform
                if lang=='rs' and platform!='misc':base=base/'src/bin'
            folder=base/name
            main=folder/('main.'+lang)
            if style=='stdin':
                main.write_text(main.read_text().replace(find,code))
                data,expected='10 32\n','42'
            else:
                data,expected='[[1,2],\n[3,4]]\n2\n\n[[0]]\n5\n','Case 1: true\nCase 2: false'
            (folder/'input.txt').write_text(data)
            run('--run',name)
            assert (folder/'output.txt').read_text().strip()==expected,name
    print('20/20 passed')
