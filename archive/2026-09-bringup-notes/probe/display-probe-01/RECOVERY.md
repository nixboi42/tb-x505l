# Recovery paths

## A. Linux boots and SSH works

From the intact package on the tablet, run `./tablet/99-rollback.sh --rollback` as root. It validates `state/stage-a/stock.dtb` against the recorded `stock.sha256`, restores it to the exact flat `/boot/sdm429-lenovo-tbx505x.dtb`, verifies the restored hash, and removes only `/etc/modprobe.d/tbx505x-display-probe-01.conf` if its contents still match `blacklist msm`. It does not touch the kernel or `/lib/modules`, unload modules or reboot. Preserve logs, then reboot manually. Transient `insmod` modules disappear at reboot.

If the script refuses because backup, hash, path, blacklist or kernel state differs, stop and inspect. Do not overwrite a changed DTB or modprobe file blindly. It preserves any preexisting msm-related modprobe files in `state/stage-a/modprobe-d-before/`; the installer never edits those files.

## B. Reviewed DTB prevents normal boot / SSH unavailable

The recovery objective is to restore **the exact saved tablet stock DTB** from `state/stage-a/stock.dtb` (whose hash is recorded in `stock.sha256`) to `/boot/sdm429-lenovo-tbx505x.dtb`, and remove the package-created blacklist if needed. The existing lk2nd and historical `pmbootstrap flasher flash_rootfs` route are documented in `/work/tbx505x/docs/BOOT_CHAIN.md` and `RECOVERY.md`, but the audit did not establish a precise offline command, partition target or live tablet rescue path. No fastboot partition name or flashing command is invented here. Confirm a working recovery route **before Stage A**.

The VM PMOS chroot stock DTB hash `f1e33bf16e6a35e945ff2bf205817f014208f94598d93600d4c27df8b5ef0637` is only a reference. It is not a substitute for the backed-up tablet file. The large original userdata recovery image expected by the audit is absent from this VM. Never use the failed c62ef... full Image as a rescue artifact.
