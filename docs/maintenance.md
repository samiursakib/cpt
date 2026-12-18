# Updating, moving and uninstalling

## Move the source

Keep the source checkout separate from the installation and problem repository. The installer copies files to the user installation. The command symlink points there. Moving the source directory leaves the installed command intact. Run `readlink -f ~/.local/bin/cpt` to verify the target.

## Update an installation

From the new source root, run [tests](testing.md), review local differences and back up the installed files. The following assumes the current VSCodium extension directory name.

```sh
app="$HOME/.local/share/cpt"
ext="$HOME/.vscode-oss/extensions/local.cpt-0.1.0"
backup=$(mktemp -d "$HOME/.local/share/cpt-update-XXXXXX")
cp -a "$app" "$backup/app" && cp -a "$ext" "$backup/extension"
```

After confirming both backups and merging custom changes, copy the files below.

```sh
cp cpt cases.py picker.py layout.lua "$app/"
cp templates/* "$app/templates/"
cp extension/extension.js extension/package.json "$ext/"
cpt --doctor
```

Reload VSCodium, reopen CPT in Neovim and verify a new problem. Existing solutions keep the templates they were created with. For rollback, restore the affected files from the backup.

## Reversible uninstall

Close editor sessions. Verify the paths in [architecture](architecture.md). Move only the CPT command link, the application directory and local extension into a dated backup outside the extensions directory. Keep the app backup because it may contain migration records. Reload VSCodium and check `command -v cpt`. No changes to the solution repository, Neovim init file or shared compiler caches are required.

[Back to CPT](../README.md)
