# Safety invariants

1. No kernel `Image` or `boot.img` is packaged or deployed.
2. The failed `c62ef...` Image is never used.
3. The Stage B MSM payload must hash to `0f7f12...b19c3`; the historical `af8baf...` MSM is forbidden.
4. Stage A must pass, followed by a verified clean Stage B baseline using the kmod-only `modprobe.blacklist=msm,ubwc_config` token.
5. Stock `/lib/modules` is never written and `depmod` is not used for the experiment.
6. Custom modules use exact-path `insmod`; required stock support dependencies use `modprobe`.
7. The actual active tablet DTB is backed up, hashed, and verified before replacement.
8. Scripts do not reboot or unload display modules automatically.
9. Only one native Stage B probe is attempted per clean boot.
10. Logs are copied off-tablet before rollback, reboot, or another experiment.
11. A black screen is not treated as proof of a kernel crash; preserve SSH and logs first.
12. Stage A requires a tested offline recovery route, not merely an SSH rollback script.
