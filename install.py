#!/usr/bin/env python3
import sys,shutil,hashlib,os
from pathlib import Path
home=Path.home()
root=Path(__file__).resolve().parent
app=home/'.local/share/cpt'
exe=home/'.local/bin/cpt'
ext=home/'.vscode-oss/extensions/local.cpt-0.1.0'
repo=Path('/mnt/extra/cp-problems')
if sys.argv[1:]==['--migrate-rust']:
    from migrate import migrate
    if not app.is_dir():sys.exit('Install CPT first.')
    migrate(repo,app)
elif sys.argv[1:]==['--cleanup']:
    if not ext.is_dir() or not exe.is_file(): sys.exit('Install and test first.')
    tasks=[repo/'rust'/x/'.vscode/tasks.json' for x in ['leetcode','codechef']]
    keys=home/'.config/VSCodium/User/keybindings.json'
    for f in tasks+[keys]:
        expected='328d83bbad509486661d6eb917542a23c23bb1e26c73c3b50dacdb171617e437' if f==keys else 'e6d111cf14983e032eca6ac799efe55cb4460bfa4b3529d7f18efd851fb49a9a'
        if f.is_symlink() or hashlib.sha256(f.read_bytes()).hexdigest()!=expected:sys.exit('Changed configuration. Skipping cleanup.')
    backup=app/'backup'
    backup.mkdir()
    for f in tasks:shutil.copy2(f,backup/(f.parents[1].name+'.json'))
    shutil.copy2(keys,backup)
    text=keys.read_text()
    keys.write_text(text[:text.index('  {\n    "key": "ctrl+alt+enter"')]+']\n')
    for f in tasks:f.unlink()
    print('Backups in',backup)
elif len(sys.argv)==1:
    for f in (app,exe,ext):
        if os.path.lexists(f):sys.exit('Already exists: '+str(f))
    app.mkdir(parents=True)
    for name in ['cpt','layout.lua','cases.py','picker.py']:shutil.copy2(root/name,app)
    shutil.copytree(root/'templates',app/'templates')
    shutil.copytree(root/'extension',ext)
    exe.parent.mkdir(parents=True,exist_ok=True)
    exe.symlink_to(app/'cpt')
    if repo.is_dir():
        for lang in ['javascript','typescript','python','go','rust']:
            for platform in ['leetcode','codechef','misc']:
                (repo/lang/platform).mkdir(parents=True,exist_ok=True)
    print('Reload VSCodium. Run cpt --doctor. Legacy tasks retained.')
else:sys.exit('Usage: python3 install.py [--cleanup | --migrate-rust]')
