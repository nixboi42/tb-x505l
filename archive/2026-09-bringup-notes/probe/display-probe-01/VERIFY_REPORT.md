# Static verification report — display-probe-01

**Result: STATICALLY VALIDATED / READY FOR CONTROLLED HARDWARE TEST.** This is a preparation result, not a hardware result. The tablet was not contacted. Stage A and Stage B have not been run. The package's `tests/package-validation.txt` records 40 PASS and 0 FAIL static checks; `tests/shell-syntax.txt` records `sh -n` PASS for all 10 tablet shell files. The mutation entry points were run *without* their action arguments on the VM and exited harmlessly. They were never run with `--apply`, `--probe`, or `--rollback`.

## PASS

| Check | Result |
|---|---|
| Exact payload identities | DTB `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`; MSM `af8baf374627c388484ced7e52833580d8861edb2d08c6bfc44586e9e556b4b6`; panel `785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6`; UBWC `397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953`. All package copies are byte-identical to source files. |
| Failed Image exclusion | No file hashes to `c62ef2a9c5787e8b14f645bc0ab174b460892e2bbc45190bbd76ca485f76db4b`; no `Image` or `boot.img` basename and no symlink in package. |
| Package integrity | 33 `SHA256SUMS` entries verify. The sums intentionally exclude this report, test outputs, state logs/backups and the sums file itself. |
| Module ABI | All three are ELF64 AArch64 with exact vermagic `7.1.3-msm89x7 SMP preempt mod_unload aarch64`; `.BTF`, `.BTF.ext`, `.BTF.base` absent. MSM has 241 `__kcfi_typeid_*` symbols. |
| Exact-path insmod strategy | Static metadata says `msm.ko` depends on `drm_exec`, `drm_gpuvm`, `gpu-sched`, `mdt_loader`, `ubwc_config`, `drm_display_helper`. The five non-UBWC dependencies and their transitive `cec`/`drm_exec` inputs exist in the VM PMOS chroot. Tablet preflight rechecks presence, then Stage B `modprobe`s those five and exact-path `insmod`s package UBWC, panel, MSM. No `/lib/modules` write or `depmod`. |
| DTB source | `dtc` decompiled payload copy. Root compatible/model, DSI0/panel/12 nm PHY, simplefb/splash and assigned clocks are recorded in `evidence/dtb-summary.txt` and `reviewed-dtb.dts`. |
| Script gates | Stage A, native probe and rollback require exact explicit action arguments. Stage B rechecks live Stage A conditions, including reboot boot ID, kernel file hash, reviewed DTB, unloaded MSM, simpledrm/card0, blacklist, live nodes and SSH context. |
| No automatic destructive action | No reboot, rmmod, depmod, `rm -rf`, kernel write or module-tree write command in tablet scripts. Rollback refuses an externally changed active DTB. |
| Existing project state | Four source artifact sizes/mtimes/modes match pre-package snapshot. All five active Git statuses match pre-package snapshots. No build, PMOS, source, docs or existing artifact was modified. |

## WARN / unresolved at static stage

- **Tablet unavailable.** Actual `/boot`/extlinux layout, kernel hash, live DT, simpledrm sysfs driver, SSH and module loadability are not verified. Scripts fail closed if these differ. Exact-path `insmod` is **statically viable**, not runtime proven.
- **Tablet stock DTB hash unknown.** VM chroot's flat DTB SHA is `f1e33bf16e6a35e945ff2bf205817f014208f94598d93600d4c27df8b5ef0637`; the installer never assumes that equals the tablet file. It backs up and hashes the actual tablet DTB. No second `/boot` backup is made because boot-selector behavior for an extra DTB filename was not proven.
- **Offline rescue command not established.** The operator must verify a recovery route capable of restoring the backed-up flat DTB before Stage A. `RECOVERY.md` gives the verified objective without inventing partition names or flash commands.
- **Historical probe ambiguity.** The first timed-out DCS command and the causal role of the pclk RCG warning remain disputed. This package captures dmesg and an ongoing kernel log; the reference modules may not emit enough packet-level trace to settle ordinal or causality without a later separately reviewed instrumentation method.
- **Target tool availability.** The future preflight checks required BusyBox/common tools. Target `modinfo` is optional: when absent, exact payload hashes tie modules to VM-verified metadata. No hardware use of these scripts was claimed.
- **DTC warnings.** Decompilation emitted preexisting structural warnings recorded in `evidence/dtc-warnings.txt`; it succeeded and the DTB was not modified.

## Audit evidence

`SOURCE_MANIFEST.tsv`, the text files and `reviewed-dtb.dts` under `evidence/`, and `tests/` hold the raw checks. The earlier `/work/tbx505x/docs` audit remains the interpretive source; no audit document was edited for this package.
