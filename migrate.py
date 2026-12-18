"""Migrate Rust directories without changing solution or testcase contents."""
from pathlib import Path
import hashlib, shutil, json, tempfile

def inventory(root):
    files={}
    for platform in ('codechef','leetcode','misc'):
        base=root/platform
        if not base.exists(): continue
        for path in base.iterdir():
            if path.name=='target': continue
            entries=path.rglob('*') if path.is_dir() else [path]
            for f in entries:
                if f.is_symlink(): raise ValueError(f'Unexpected link: {f}')
                if f.is_file() and f.name in ('main.rs','input.txt','output.txt'):
                    files[str(f.relative_to(root))]=hashlib.sha256(f.read_bytes()).hexdigest()
    return files

def migrate(repo,app):
    rust=repo/'rust'
    if not rust.is_dir(): raise ValueError('Missing Rust repository')
    chef=rust/'codechef'
    leet=rust/'leetcode'
    moves=[]
    for src in (chef/'src/bin').iterdir():
        if src.name=='demo':
            dest=chef/'demo'
        elif src.name.isupper():
            dest=src.with_name(src.name.lower().replace('_','-'))
        else:continue
        moves.append((src,dest))
    for name in ('island-perimeter','verifying-an-alien-dictionary'):
        if (leet/name).is_dir():moves.append((leet/name,leet/'src/bin'/name))
    for src,dest in moves:
        if src.is_symlink() or not (src/'main.rs').is_file() or dest.exists() or dest.is_symlink():
            raise ValueError(f'Unsafe move: {src} -> {dest}')
    if len(set(d for _,d in moves))!=len(moves):raise ValueError('Duplicate destination')
    before=inventory(rust)
    backup=Path(tempfile.mkdtemp(prefix='rust-backup-',dir=app))
    print('Rust backup:',backup)
    shutil.copytree(rust,backup/'rust',symlinks=True,ignore=shutil.ignore_patterns('target'))
    if inventory(backup/'rust')!=before:raise RuntimeError('Backup verification failed')
    expected={}
    for name,digest in before.items():
        f=rust/name
        for src,dest in moves:
            if f.is_relative_to(src):
                f=dest/f.relative_to(src)
                break
        expected[str(f.relative_to(rust))]=digest
    (backup/'migration.json').write_text(json.dumps(dict(before=before,after=expected,moves=[[str(a),str(b)] for a,b in moves]),indent=2))
    done=[]
    try:
        for src,dest in moves:
            src.rename(dest)
            done.append((src,dest))
        if inventory(rust)!=expected:raise RuntimeError('Content mismatch')
    except BaseException:
        for src,dest in reversed(done):dest.rename(src)
        raise
    print('Verified',len(before),'protected files;',len(done),'directory moves')
