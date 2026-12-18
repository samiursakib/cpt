# Legacy Rust migration and backups

These operations are specific to the original /mnt/extra/cp-problems installation. **Skip them on fresh installs and already migrated machines.** Stop active builds and save work before moving directories.

| Operation | Effect |
|---|---|
| `python3 install.py --migrate-rust` | Backs up Rust excluding target directories, normalizes uppercase CodeChef folders, moves demo outside Cargo discovery and moves two standalone LeetCode problems into src/bin. |
| `python3 install.py --cleanup` | Checks the exact original task and shortcut file hashes, backs them up and removes the two project-specific Rust tasks and shortcut. |

The [migration script](../migrate.py) records paths and SHA-256 hashes of main.rs, input.txt and output.txt in migration.json. It checks the moved files and reverses completed moves on verification failure. No solution is executed. Check git status, inspect the recorded paths and verify both Cargo packages.

For recovery, preserve newer edits first. Compare the current tree with the rust directory in the timestamped backup. Reverse the recorded moves individually where destinations are free. Restore missing files from the backup. To recover editor configuration, merge the saved keybindings.json into VSCodium User settings and restore each saved platform JSON as rust/<platform>/.vscode/tasks.json. Avoid overwriting later customizations.

[Back to CPT](../README.md)
