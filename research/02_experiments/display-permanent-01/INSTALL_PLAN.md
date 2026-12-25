# Gated permanent installation

1. Freeze/check exact package; preserve full module tree, extlinux, initramfs, reviewed DTB, modprobe and mkinitfs configuration. Copy and hash backup off-tablet.
2. Replace only canonical compressed MSM/UBWC; add INX panel in existing generated-panel hierarchy. No source changes, rebuild, GPU configuration changes or running-module operations.
3. depmod -a 7.1.3-msm89x7. Verify single canonical paths, decompressed exact hashes, vermagic and dry-run dependencies/DT aliases.
4. Include INX panel through /etc/mkinitfs/modules/50-tbx505x-display.modules. Normal MSM dependencies include UBWC. Panel OF alias supports udev discovery after DSI host registration; use no softdep absent demonstrated need.
5. Installed `mkinitfs -no-bootdeploy` generates in a temporary directory then removes it without exporting an archive. Use actual `mkinitfs -d <new staging directory>` with the unchanged kernel copied there. Audited boot-deploy hooks are absent and flash-on-update disabled. boot-deploy writes only staged boot files; install only its verified initramfs, never its generated extlinux or DTBs. Existing distro deviceinfo merges initramfs-extra into one archive. Verify all fixed module bytes; no old duplicates or display blacklist in archive.
6. Keep already-correct canonical DTB/fdtdir selection; no unnecessary DTB rewrite.
7. Only after all gates and usable offline rollback: preserve/move ONLY /etc/modprobe.d/tbx505x-display-probe-02.conf, remove ONLY ` modprobe.blacklist=msm,ubwc_config` from active append line. Show exact diff first. Keep all other args/configuration. Sync.
8. First automatic reboot; no manual module loads. Read-only checks and user visual confirmation. If success, two additional fresh boots with no file changes. Stop on failure and preserve evidence.

No startup scripts, sleeps, source/build changes, Goodix/HS-timeout investigation or GPU reconfiguration.
