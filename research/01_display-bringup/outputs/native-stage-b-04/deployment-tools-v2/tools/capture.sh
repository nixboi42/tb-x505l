#!/bin/sh
set -u
. /root/tbx505x-display-probe-05-native-04-v2/tools/common.sh
out=${1:?new snapshot path required}
[ ! -e "$out" ] || exit 1
mkdir "$out" || exit 1
date -Iseconds > "$out/date.txt"
cat /proc/sys/kernel/random/boot_id > "$out/boot-id.txt"
cat /proc/uptime > "$out/uptime.txt"
uname -a > "$out/uname.txt"
cat /proc/cmdline > "$out/cmdline.txt"
cat /proc/modules > "$out/proc-modules.txt"
lsmod > "$out/lsmod.txt" 2>&1
ls -la /dev/dri > "$out/dev-dri.txt" 2>&1
ls -lR /sys/class/drm > "$out/sys-class-drm.txt" 2>&1
readlink /sys/class/drm/card0/device/driver > "$out/card0-driver.txt" 2>&1 || :
cat /proc/fb > "$out/proc-fb.txt"
dmesg > "$out/dmesg-full.txt" 2>&1
journalctl -k -b --no-pager -o short-monotonic > "$out/journal-kernel.txt" 2>&1
grep -n -B5 -A10 'TBX505X_TRACE:' "$out/dmesg-full.txt" > "$out/trace-context.txt" || :
grep 'TBX505X_TRACE:' "$out/dmesg-full.txt" > "$out/trace.txt" || :
grep -Ei 'msm|mdss|mdp|dsi|panel|ili9881|dma|irq|CMD_DMA_DONE|timeout|clk|rcg|pll|phy|vcca|regulator|iommu|frame|vblank|simpledrm' "$out/dmesg-full.txt" > "$out/focus.txt" || :
{
    for f in /sys/class/drm/card*/status /sys/class/drm/card*/enabled /sys/class/drm/card*/modes /sys/class/drm/card*/dpms /sys/kernel/debug/dri/*/name /sys/kernel/debug/dri/*/clients /sys/kernel/debug/dri/*/state /sys/kernel/debug/dri/*/framebuffer /sys/kernel/debug/clk/clk_summary /sys/kernel/debug/regulator/regulator_summary; do
        [ -r "$f" ] || continue
        printf '\n===== %s =====\n' "$f"
        timeout 5 cat "$f" || :
    done
} > "$out/drm-clock-regulator-state.txt" 2>&1
{
    for d in /sys/bus/platform/devices/*display* /sys/bus/platform/devices/*dsi* /sys/bus/platform/devices/*phy* /sys/bus/platform/devices/*mdp* /sys/bus/mipi-dsi/devices/*; do
        [ -d "$d" ] || continue
        ls -la "$d"
        for f in "$d"/power/runtime_status "$d"/power/runtime_active_time "$d"/power/runtime_suspended_time "$d"/uevent; do [ ! -r "$f" ] || { printf '\n%s\n' "$f"; cat "$f"; }; done
    done
    ls -lR /sys/class/backlight /sys/class/graphics
    cat /proc/interrupts
} > "$out/display-sysfs-and-irqs.txt" 2>&1
sha256sum /boot/extlinux/extlinux.conf /boot/vmlinuz /boot/initramfs /boot/sdm429-lenovo-tbx505x.dtb > "$out/boot-artifacts.sha256"
sha256sum "$PKG"/payload/modules/*.ko "$PKG"/payload/dtb/*.dtb > "$out/payloads.sha256"
date -Iseconds > "$out/capture-complete.txt"
printf 'CAPTURE_COMPLETE %s\n' "$out"
