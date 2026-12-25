# DISPLAY-PROBE-02 controlled hardware checklist

## Before Stage A

- [ ] Verify `sha256sum -c SHA256SUMS` from the package root.
- [ ] Confirm tablet identity, kernel, simpledrm/card0, unloaded `msm`, extlinux layout, active DTB hash, stock module hashes, mounts and free space.
- [ ] Confirm a tested offline route that can restore the exact saved `/boot/sdm429-lenovo-tbx505x.dtb` if normal boot and SSH fail.
- [ ] Obtain explicit Stage A approval.
- [ ] Run `00-preflight.sh` and `01-capture-baseline.sh`; preserve their output off-tablet.

## Stage A — reviewed DTB only

- [ ] Run `10-stage-a-install-dtb.sh --apply`.
- [ ] Confirm the stock DTB backup/hash, extlinux evidence copy/hash, boot-kernel hash, modprobe evidence, and package blacklist path.
- [ ] Confirm that neither the kernel Image nor `/lib/modules` changed.
- [ ] Stop and obtain separate reboot approval.
- [ ] After reconnect, run `11-stage-a-verify.sh` and require exactly `STAGE_A_PASS`.

## Stage B — patched/traced native probe

- [ ] Require the reviewed DTB and a clean simpledrm/card0 boot with exactly `modprobe.blacklist=msm,ubwc_config`, no `module_blacklist=msm,ubwc_config`, and MSM/UBWC/panel modules absent.
- [ ] Stop and obtain separate Stage B approval.
- [ ] Verify MSM payload SHA `0f7f12dda7d5d8861771b8a9571acf7a59c44d2faae69ba4d232641f7f1b19c3`.
- [ ] Run `20-stage-b-preflight.sh`.
- [ ] Run `21-stage-b-native-probe.sh --probe` once in this boot.
- [ ] Run `22-stage-b-capture.sh` if SSH remains available.
- [ ] Copy `state/logs` off-tablet before rollback or reboot.

## Return to baseline

- [ ] If Linux and SSH work, use `99-rollback.sh --rollback`, preserve logs, then reboot only with approval.
- [ ] If normal boot/SSH fail, use only the pre-verified offline restore procedure. Do not invent fastboot partitions or flashing commands.
