# Safety invariants

1. The existing working kernel Image is untouched. No Image/boot.img is packaged.
2. Full Image SHA `c62ef2a9c5787e8b14f645bc0ab174b460892e2bbc45190bbd76ca485f76db4b` is failed and never deployed; its misleading `known-good` path is ignored.
3. Stage A must boot and report `STAGE_A_PASS` before Stage B.
4. Stage B reruns the actual Stage A state checks; a marker file alone never authorizes it.
5. Stock `/lib/modules` is never written or replaced. Stock dependencies use `modprobe`; custom modules use exact-path `insmod`.
6. The current tablet DTB is backed up, hashed and verified before replacement. Its hash is not assumed from the VM chroot.
7. Scripts do not reboot automatically. The operator controls reboot and reconnection.
8. No automatic module unload or aggressive rmmod sequence exists.
9. Every custom binary is hash-verified before use; package `SHA256SUMS` is also checked.
10. Kernel and system state are captured before and after probing. Preserve `state/logs`, even if the screen fails.

`10-stage-a-install-dtb.sh --apply`, `21-stage-b-native-probe.sh --probe`, and `99-rollback.sh --rollback` are the only mutation entry points. Running them without their exact argument makes no changes. The first/second DCS command and pclk warning causality are unresolved; the logs must settle them without assuming either conclusion.
