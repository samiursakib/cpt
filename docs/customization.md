# Customize CPT

## Templates

Edit the corresponding source file under [templates](../templates/) and test it with `python3 smoke.py`. Copy the reviewed file into the installed templates directory. Example from the source root:

```sh
diff -u ~/.local/share/cpt/templates/function.py templates/function.py
cp templates/function.py ~/.local/share/cpt/templates/function.py
```

Preserve any installed custom edits before copying. Changes apply to newly generated files. Keep the function marker on line one, including the offline suffix for Rust. Add reusable readers outside solve. Write diagnostic helpers to stderr.

## Editors

Change the width fraction in [layout.lua](../layout.lua) and matching group sizes in [extension.js](../extension/extension.js). Keep adjacent group sizes summing to one. For shortcuts edit the Lua buffer mappings and [extension manifest](../extension/package.json). Preserve the diagnostics focus conditions. Follow [maintenance](maintenance.md) to deploy.

## Extend the CLI

For a new language, add its flag and runtime to the CLI, both templates, source-file detection in the extension, doctor checks and test fixtures. For another platform first consider misc. A dedicated platform also needs argument validation, creation paths, search paths, installer directories and help text. Test both directory modes.

[Back to CPT](../README.md)
