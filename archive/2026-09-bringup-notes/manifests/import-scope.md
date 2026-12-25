# Initial Git import scope

Source: the Debian 13 ARM64 VM at `/work/tbx505x`, cross-checked against the verified 2026-09-27 migration handoff (ZIP SHA256 `e3eb99430412c5eefc726fb7ff80fd7ed540b86b6691908c9799f58a6e95acb5`).

The complete `analysis/module-audit-01` semantic audit and latest focused patch review were copied without edits. The three latest patch files are also surfaced under `patches/display/`.

The documentation import includes files up to 1 MiB from `/work/tbx505x/docs`. Larger generated recovery inventories and `recovery-reports/worktree-state` Git metadata/working-tree snapshots were left in the handoff/VM. They are historical recovery artifacts, not ordinary project documentation. The repository excludes the old probe's binary payload; its scripts and manifests remain explicitly historical. Reference DTB and modules can be packaged in a future GitHub Release after a reviewed release plan.

No kernel Image, boot/recovery/userdata image, stock firmware dump, build tree, pmbootstrap chroot, migration ZIP, or secret is intentionally included.
