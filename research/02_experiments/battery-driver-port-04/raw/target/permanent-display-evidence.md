# PERMANENT_DISPLAY_INSTALL_COMPLETE

All three fresh boots automatically produced native display. No manual module insertion, source rebuild, display behavior change or GPU configuration change. No deployment files changed between boots. Tests are fresh software reboots, not power-disconnected cold boots.

| Boot | Boot ID | Technical | User image/brightness/backlight/smoothness |
|---|---|---|---|
| 1 | <UUID> | PASS | "all works" |
| 2 | <UUID> | PASS | "yes" |
| 3 | <UUID> | PASS | "yes" |

Every boot: 7.1.3-msm89x7/aarch64; unchanged reviewed DTB, kernel, initramfs and extlinux hashes; loaded MSM/UBWC/INX srcversions and GNU build-ID notes match frozen artifacts; /dev/dri/card1 and /dev/dri/renderD128 present; card1-DSI-1 connected/enabled; active 800x1280 mode at ~60 Hz; Phoc/Phosh running; Phoc EGL driver msm, GL vendor freedreno, renderer FD505; SSH usable. No FIFO overflow or MDP/DPU underrun in captured logs. No further hardware action after boot #3.

## Permanent artifacts

Hashes below identify raw module ELF bytes after Zstandard decompression.

| Artifact | SHA256 | Installed path |
|---|---|---|
| DTB | 4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d | /boot/sdm429-lenovo-tbx505x.dtb |
| UBWC | 397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953 | /lib/modules/7.1.3-msm89x7/kernel/drivers/soc/qcom/ubwc_config.ko.zst |
| INX | 785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6 | /lib/modules/7.1.3-msm89x7/kernel/drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.ko.zst |
| MSM | cdae6297c19428f9421bbaaf831745b871396dd7a8fb2219079468c8a918ff74 | /lib/modules/7.1.3-msm89x7/kernel/drivers/gpu/drm/msm/msm.ko.zst |

Original proven package remains 81268857338521071aa19dfb174e2173591de408c3757f5f72df4bdf75f1baf1. No substitute clean build. ABI gate: all AArch64, correct release/vermagic, this_module=0x500, no MODVERSIONS; MSM/panel init KCFI=0x6fbb3035, UBWC no init entry. Live config CFI/BTF_MODULES retained; binaries unchanged deployment BTF state. Source identity RELATED_SOURCE, not newly claimed exact stock-source identity.

## Initramfs and automatic ordering

- Old /boot/initramfs: 9e28c0e0f3f8c121fcb03758c53ab0178a28c09505ab9690fbe0eae235e9af66.
- New /boot/initramfs: bddce4ef553fdfe15e1d2f98b933edb16880c660bd2371a5b7f03d4916648d54.
- Old archive contained stock MSM 5561d868296a04722b5a29b9c9fb916571ece6025574834a6dda522cc5888c97 and UBWC 4d72c9bcd301f6412cb2f60e41e0d03fb4ba81d4f8edfe2ff1299272c615411f; INX absent.
- New archive inspected completely: 428 entries, one exact fixed copy of each module, correct modules.dep and panel alias; no display blacklist or old duplicate. See FINAL_INITRAMFS_ANALYSIS.json and ARTIFACT_ABI_GATE.json.
- Actual installed tool: postmarketos-mkinitfs 2.11.1-r0 + boot-deploy 0.24.0-r0, staged with `mkinitfs -d /root/tbx505x-display-permanent-01/generated-final`. Installed ONLY staged initramfs. Generated staged extlinux/stock DTBs were NOT installed.
- Existing canonical reviewed DTB/fdtdir selection preserved. /boot/vmlinuz remains a9bdef0b8aeb80231576b4859bd80d2fb7a7e0387bb594111309b4cfa5f7022d.
- Normal first-stage `modprobe -a` list already requests MSM; kmod resolves ordinary dependencies and fixed UBWC first. MSM registers DSI host/child; normal udev OF alias loads INX; deferred component binding completes native DRM. Exact concurrent event ordering is not individually timestamped, but dependency/alias resolution and automatic outcome are proven. No softdep/startup-insmod script/sleep added.
- Only new mkinitfs packaging override: /etc/mkinitfs/modules/50-tbx505x-display.modules includes INX, ensuring it is available during early udev coldplug.
- Early GPU firmware lookups in initramfs returned -2; after real-root startup Phoc uses working Freedreno/FD505 with populated GPU rings. They did not prevent the GPU/display baseline and were not investigated or changed. Phoc configure-timeout messages on boots 1/2 are recorded separately, not misclassified as DSI HS timeout. No HS-timeout fix attempted.

## Exact boot configuration change

Only active append line changed:

```diff
-	append quiet splash plymouth.ignore-serial-consoles plymouth.prefer-fbcon pmos_boot_uuid=<UUID> pmos_root_uuid=<UUID> pmos_rootfsopts=defaults modprobe.blacklist=msm,ubwc_config
+	append quiet splash plymouth.ignore-serial-consoles plymouth.prefer-fbcon pmos_boot_uuid=<UUID> pmos_root_uuid=<UUID> pmos_rootfsopts=defaults
```

Unchanged kernel /vmlinuz, fdtdir /, initrd /initramfs, timeout/default/label. Rootfs /etc/modprobe.d/tbx505x-display-probe-02.conf (`blacklist msm`) moved intact into rollback directory. All unrelated arguments/blacklist files preserved. Installed extlinux SHA256 d7c10e0534548af23d1c9b237b8b46137834793d1148d709c7a798de01faaa5f. No display blacklist remains.

## Rollback and preservation

On tablet: /root/tbx505x-display-permanent-01/pre-install.tar.gz and offline-restore.sh. Complete old module tree (including dependency indexes), old extlinux/initramfs/DTB and modprobe/mkinitfs configuration preserved before installation. Rollback archive SHA256 fc296481492b5f617b349a606c2e197749f4c4dd53dcb249cff4fca2bb1ff804, byte-verified off-tablet as PRE_INSTALL.tar.gz. Current successful pre-change boot evidence is PRE_BOOT_STATE.tar.gz.

Offline procedure: ROLLBACK_PLAN.md and session-files/permanent01-offline-restore.sh. Uses existing initramfs Volume-Down USB ACM root debug shell (no Wi-Fi/SSH); confirmed by installed code, not a separate recovery hardware test. Early kernel/USB failure would require external recovery; unchanged kernel/USB reduces but does not eliminate that risk. No assumptions about TWRP; user reports files are not important. Do not erase/format userdata or flash stock firmware as a substitute for scoped rollback.

All raw boot evidence, exact artifacts, gate receipts and local backups are under this directory. Validation complete; cleanup/layout mystery, Goodix, historical HS timeout and GPU changes remain deferred.
