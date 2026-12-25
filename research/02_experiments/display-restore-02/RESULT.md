# Display restore 02 (2026-12-06)

## Cause
2026-10-06 20:38: installing Sxmo ran the postmarketos-mkinitfs trigger. boot-deploy copied every
deviceinfo_dtb from /boot/dtbs into /boot, replacing the reviewed DTB
(4eeb4cce...) with the stock /boot/dtbs/qcom/sdm429-lenovo-tbx505x.dtb (f1e33bf1...). The stock DTB has
MDSS/DSI status "disabled", no panel@0 node, and a simple-framebuffer, so msm never bound. The
fixed msm/ubwc/INX modules and the regenerated initramfs (f453ed32...) were still correct.

## Fix (no partition flashed; kernel, initramfs, extlinux unchanged)
- Reviewed DTB 4eeb4cce... put back at /boot/sdm429-lenovo-tbx505x.dtb and at
  /boot/dtbs/qcom/sdm429-lenovo-tbx505x.dtb (the boot-deploy source, so future mkinitfs runs copy it).
- Reference copy: /usr/local/share/tbx505x-display/sdm429-lenovo-tbx505x.dtb
- Guard: /usr/local/sbin/tbx505x-display-dtb-guard, run by tbx505x-display-dtb-guard.service at boot and by
  tbx505x-display-dtb-guard.path whenever either DTB file changes. Restores the reviewed DTB if the hash
  differs, only while the 7.1.3-msm89x7 INX panel module exists. Tested: copying the stock DTB over it was
  reverted within a second.
- Backup of the pre-fix state on tablet: /root/tbx505x-display-restore-02/pre-restore.tar.gz
  (sha256 1711467665b45c849d282cd97fca3479aae6569cb6e88eaf11af179431efa628). Stock DTB copy in live/.

## Verification: 3 fresh reboots, no manual steps
<UUID>, <UUID>, <UUID>:
msm, ubwc_config, panel_inx_ili9881c_800p loaded; card1-DSI-1 connected/enabled 800x1280; backlight
1a94000.dsi.0 160/4095; phoc + phosh running. Only errors: the known a530_pm4.fw -2 from initramfs.

## Not covered
A kernel package upgrade would replace the fixed modules; the guard then stands down. Pinning the kernel
(apk add 'linux-postmarketos-qcom-msm89x7=7.1.3-r0') was not done.

## Undo
doas systemctl disable --now tbx505x-display-dtb-guard.path tbx505x-display-dtb-guard.service, remove the
unit files, script and /usr/local/share/tbx505x-display, then restore from pre-restore.tar.gz.
