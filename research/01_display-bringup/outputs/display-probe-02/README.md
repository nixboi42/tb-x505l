# DISPLAY-PROBE-02 — PATCHED + TRACED MSM

**NOT YET HARDWARE VALIDATED.** This package is prepared for the Lenovo Tab M10 HD TB-X505X running `7.1.3-msm89x7`. It contains the reviewed DTB, unchanged reference panel and UBWC modules, and a newly rebuilt MSM DRM module with the reviewed VCCA fix, PM/clock error propagation, and temporary `TBX505X_TRACE` instrumentation.

The new Stage B MSM payload SHA256 is `0f7f12dda7d5d8861771b8a9571acf7a59c44d2faae69ba4d232641f7f1b19c3`.

The historical `af8baf...` MSM module is not included and must not be used for Stage B. No kernel `Image`, `boot.img`, or failed `c62ef...` binary is included. The working kernel Image and `/lib/modules` must remain unchanged.

Stage A and Stage B are separate. Before Stage B, the tablet must boot the reviewed DTB with the exact `modprobe.blacklist=msm,ubwc_config` cmdline token, no kernel `module_blacklist` token, unloaded MSM/UBWC/panel modules, and simpledrm/card0 intact. `20-stage-b-preflight.sh` now validates that live semantic baseline rather than requiring the historical Stage A whole-file extlinux hash. The mutation entry points require exact action arguments and never reboot automatically.

Stage A preserves the actual live stock DTB and its hash, the current extlinux configuration and hash, the boot kernel hash, boot ID, and any existing msm-related modprobe configuration under `state/stage-a/` before replacing the DTB or creating the dedicated blacklist.

## Payload

- reviewed DTB: `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`
- patched/traced MSM: `0f7f12dda7d5d8861771b8a9571acf7a59c44d2faae69ba4d232641f7f1b19c3`
- reference panel: `785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6`
- reference UBWC: `397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953`

All three modules are ELF64 AArch64 objects with vermagic `7.1.3-msm89x7 SMP preempt mod_unload aarch64`. MSM dependencies are `drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper`. The MSM payload retains 241 KCFI type-ID symbols and module-init type ID `0x6fbb3035`; BTF sections are absent. It is not stripped.

## Safety gate

Before copying or applying this package, require all of the following:

1. live tablet identity and read-only baseline captured;
2. actual active DTB and stock modules hashed;
3. precise, tested offline recovery route capable of restoring the saved tablet DTB if SSH does not return;
4. explicit operator approval for Stage A.

The handoff does not establish a precise offline restore command or partition target. SSH rollback alone is not sufficient. Read `SAFETY.md`, `DEPLOY_CHECKLIST.md`, and `RECOVERY.md` before hardware use.

## Controlled command sequence (only after gates pass)

Place the intact package at `/root/tbx505x-display-probe-02` or another verified root-owned writable path:

```sh
cd /root/tbx505x-display-probe-02
sha256sum -c SHA256SUMS
./tablet/00-preflight.sh
./tablet/01-capture-baseline.sh
./tablet/10-stage-a-install-dtb.sh --apply
# Stop. Reboot only after separate approval, then reconnect:
./tablet/11-stage-a-verify.sh
# Stop. Prepare and verify the clean modprobe.blacklist Stage B baseline, then obtain separate native Stage B approval:
./tablet/20-stage-b-preflight.sh
./tablet/21-stage-b-native-probe.sh --probe
./tablet/22-stage-b-capture.sh
```

Preserve `state/` off-tablet before any reboot or further experiment. One native probe is allowed per clean boot. Do not unload display modules aggressively or retry in the same boot.
