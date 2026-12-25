#!/bin/sh
# Read-only Stage B snapshot. OUT must be a new directory.
set -u
OUT=${1:?snapshot path required}
[ "$(id -u)" = 0 ] || exit 1
[ ! -e "$OUT" ] || exit 1
mkdir "$OUT" || exit 1
date -Iseconds > "$OUT/date.txt"
cat /proc/uptime > "$OUT/uptime.txt"
cat /proc/sys/kernel/random/boot_id > "$OUT/boot-id.txt"
uname -a > "$OUT/uname.txt"
cat /proc/cmdline > "$OUT/cmdline.txt"
cat /proc/modules > "$OUT/proc-modules.txt"
lsmod > "$OUT/lsmod.txt" 2>&1 || :
ls -la /dev/dri > "$OUT/dev-dri.txt" 2>&1 || :
ls -lR /sys/class/drm > "$OUT/sys-class-drm.txt" 2>&1 || :
readlink /sys/class/drm/card0/device/driver > "$OUT/card0-driver.txt" 2>&1 || :
cat /proc/fb > "$OUT/proc-fb.txt" 2>&1 || :
ls -lR /sys/class/graphics > "$OUT/sys-class-graphics.txt" 2>&1 || :
ls -lR /sys/class/backlight > "$OUT/sys-class-backlight.txt" 2>&1 || :
{
    for f in /sys/class/drm/card*/status /sys/class/drm/card*/enabled /sys/class/drm/card*/modes /sys/class/drm/card*/dpms; do
        [ -r "$f" ] || continue
        printf '%s: ' "$f"
        cat "$f"
    done
} > "$OUT/drm-connector-state.txt" 2>&1 || :
{
    for f in /sys/kernel/debug/dri/*/name /sys/kernel/debug/dri/*/clients /sys/kernel/debug/dri/*/state /sys/kernel/debug/dri/*/framebuffer; do
        [ -r "$f" ] || continue
        printf '\n===== %s =====\n' "$f"
        cat "$f"
    done
} > "$OUT/drm-debugfs-safe.txt" 2>&1 || :
dmesg > "$OUT/dmesg-full.txt" 2>&1 || :
grep -Ei 'TBX505X|drm|simpledrm|simple-framebuffer|msm|mdss|mdp|dpu|dsi|panel|ili9881|cmd|dma|irq|timeout|frame|vblank|clk|clock|rcg|pll|phy|vcca|regulator|iommu' "$OUT/dmesg-full.txt" > "$OUT/dmesg-focus.txt" 2>&1 || :
journalctl -k -b --no-pager -o short-monotonic > "$OUT/journal-kernel.txt" 2>&1 || :
[ -r /sys/kernel/debug/clk/clk_summary ] && cat /sys/kernel/debug/clk/clk_summary > "$OUT/clk-summary.txt" 2>&1 || :
[ -r /sys/kernel/debug/regulator/regulator_summary ] && cat /sys/kernel/debug/regulator/regulator_summary > "$OUT/regulator-summary.txt" 2>&1 || :
sha256sum /boot/sdm429-lenovo-tbx505x.dtb /boot/extlinux/extlinux.conf /boot/vmlinuz /boot/initramfs > "$OUT/boot-artifacts.sha256"
pkg=/root/tbx505x-display-probe-02-native-01
sha256sum "$pkg"/payload/dtb/*.dtb "$pkg"/payload/modules/*.ko > "$OUT/payloads.sha256"
{
    for n in \
        /proc/device-tree/soc@0/display-subsystem@1a00000 \
        /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000 \
        /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000/panel@0 \
        /proc/device-tree/soc@0/display-subsystem@1a00000/phy@1a94400 \
        /proc/device-tree/chosen/framebuffer@90001000; do
        printf '%s\n' "$n"
        [ -r "$n/compatible" ] && tr '\000' '\n' < "$n/compatible"
        if [ -r "$n/status" ]; then tr -d '\000' < "$n/status"; printf '\n'; fi
    done
} > "$OUT/display-dt-nodes.txt"
date -Iseconds > "$OUT/capture-complete.txt"
printf 'CAPTURE_COMPLETE %s\n' "$OUT"

