# TB-X505X Stage A2 autoload diagnosis

No boot configuration was changed during this investigation. Stock MSM/UBWC were not unloaded, the reviewed DTB was retained, and Stage B was not run.

## Evidence chain

1. The postmarketOS initramfs enters Stage 2 at kernel time `0.957131`.
2. Embedded `init_2nd.sh` immediately calls `setup_udev`.
3. Embedded `setup_udev` starts `udevd`, runs `udevadm trigger --type=devices --action=add`, and waits for coldplug to settle.
4. Embedded `80-drivers.rules` invokes the udev kmod builtin for every device exposing `MODALIAS`.
5. `/sys/bus/platform/devices/1a00000.display-subsystem/modalias` is `of:Ndisplay-subsystemT(null)Cqcom,mdss`; the live alias database maps `of:N*T*Cqcom,mdss` to `msm`.
6. The Adreno platform device also has an alias resolving to MSM. Udev initialized MDSS at `1352629` microseconds and GPU at `1352935` microseconds, so MDSS is the first observed MSM-matching coldplug device.
7. `ubwc_config` exports no alias. MSM's dependency metadata explicitly includes `ubwc_config`, and `/proc/modules` shows UBWC held by MSM.
8. Earliest driver evidence is the UBWC diagnostic at kernel time `1.706789`, followed by the MSM MDSS probe failure at `1.707801`.
9. The root filesystem is not mounted until `5.156948`. The current initramfs contains no modprobe configuration, so `/etc/modprobe.d/tbx505x-display-probe-02.conf` was unavailable to the initramfs udev coldplug.
10. `systemd-modules-load.service` did not request MSM or UBWC. Its log records only built-in `uinput` plus insertion of `uhid` and `i2c_dev`.

## Exact kernel support

Restored source commit `57ea9b913b941efb86215f9997e13c8ad7172986` implements `module_blacklist=` in `kernel/module/main.c`:

- comma-separated module names;
- checked during `early_mod_check()` before module insertion;
- rejected with `-EPERM` when the ELF module's internal name matches;
- exact name comparison without hyphen/underscore normalization;
- effective regardless of which userspace loader requests insertion;
- irrelevant to built-in drivers, which do not traverse the loadable-module path.

The running kernel exposes `/sys/module/kernel/parameters/module_blacklist`; its current value is `(null)`. The two targets are loadable modules named exactly `msm` and `ubwc_config`.

## Stage A2 approval gate

MSM AUTOLOAD CAUSE: initramfs udev coldplug processes the reviewed DT's live `qcom,mdss` platform modalias (and also sees the live Adreno alias); both resolve directly to stock `msm`.

UBWC AUTOLOAD CAUSE: dependency autoload by MSM. `ubwc_config` has no independent alias.

ROOTFS BLACKLIST FAILURE REASON: the load occurs in initramfs before rootfs mount, and the initramfs contains no modprobe configuration. The rootfs `blacklist msm` was therefore unavailable to the udev kmod builtin at load time.

KERNEL `module_blacklist` SUPPORT: **YES**.

RECOMMENDED EARLY BLACKLIST: `module_blacklist=msm,ubwc_config`

FILE TO MODIFY: `/boot/extlinux/extlinux.conf`

CURRENT CONFIG SHA256: `d7c10e0534548af23d1c9b237b8b46137834793d1148d709c7a798de01faaa5f`

BACKUP PLAN: create a new non-overwriting `/root/tbx505x-display-probe-02/state/stage-a2/`; copy and hash the current extlinux file; record current cmdline, kernel, active reviewed DTB, existing stock-DTB backup, boot ID, module state, and blacklist; append only the recommended argument to the sole active `append` line using a verified same-directory temporary file; sync and preserve the resulting state off-tablet before reboot. Do not alter the kernel, DTB, initramfs, `/lib/modules`, or module files.

Current verified identities:

- Active reviewed DTB: `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`
- Existing stock-DTB rollback copy: `f1e33bf16e6a35e945ff2bf205817f014208f94598d93600d4c27df8b5ef0637`
- Fresh pre-change snapshot archive: `39de8632a5c29c80e726e95ef34faacc2c3eb5fa4e3c7c0d82e51748a43b901d`

Status: **STOPPED BEFORE BOOT-CONFIGURATION MUTATION**.
