#!/bin/sh
set -eu
HERE=$(CDPATH= cd "$(dirname "$0")" && pwd -P)
PKG=$(CDPATH= cd "$HERE/.." && pwd -P)
. "$HERE/common.sh"
LOGBASE=$PKG/state/logs
mkdir -p "$LOGBASE"
STAMP=$(date -u +%Y%m%dT%H%M%SZ)
OUT=$LOGBASE/$STAMP-$$
mkdir "$OUT"
date -u +%Y-%m-%dT%H:%M:%SZ > "$OUT/date.txt"
uname -a > "$OUT/uname.txt"
cat /proc/cmdline > "$OUT/cmdline.txt"
if [ -r /proc/device-tree/compatible ]; then tr '\000' '\n' < /proc/device-tree/compatible > "$OUT/live-compatible.txt"; fi
if [ -r /proc/device-tree/model ]; then tr -d '\000' < /proc/device-tree/model > "$OUT/live-model.txt"; fi
cat /proc/modules > "$OUT/proc-modules.txt"
if command -v lsmod >/dev/null 2>&1; then lsmod > "$OUT/lsmod.txt" 2>&1 || :; fi
ls -la /dev/dri > "$OUT/dev-dri.txt" 2>&1 || :
ls -lR /sys/class/drm > "$OUT/sys-class-drm.txt" 2>&1 || :
if [ -e /sys/class/drm/card0/device/driver ]; then readlink /sys/class/drm/card0/device/driver > "$OUT/card0-driver.txt" 2>&1 || :; fi
if [ -r /boot/extlinux/extlinux.conf ]; then cat /boot/extlinux/extlinux.conf > "$OUT/extlinux.conf"; fi
{
    for f in /boot/vmlinuz "$ACTIVE_DTB" /boot/dtbs/qcom/sdm429-lenovo-tbx505x.dtb; do
        if [ -f "$f" ]; then sha256sum "$f"; fi
    done
} > "$OUT/boot-sha256.txt"
{
    for n in msm ubwc_config drm_exec drm_gpuvm gpu-sched mdt_loader drm_display_helper; do
        find "/lib/modules/$(uname -r)" -type f -name "$n.ko*" -print 2>/dev/null || :
    done
} > "$OUT/stock-module-paths.txt"
if command -v modinfo >/dev/null 2>&1; then
    for f in "$PKG"/payload/modules/*.ko; do modinfo "$f"; done > "$OUT/payload-modinfo.txt" 2>&1 || :
fi
{
    for n in /proc/device-tree/soc@0/display-subsystem@1a00000 /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000 /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000/panel@0 /proc/device-tree/soc@0/display-subsystem@1a00000/phy@1a94400 /proc/device-tree/chosen/framebuffer@90001000; do
        printf '%s\n' "$n"
        if [ -r "$n/compatible" ]; then tr '\000' '\n' < "$n/compatible"; fi
        if [ -r "$n/status" ]; then tr -d '\000' < "$n/status"; printf '\n'; fi
    done
} > "$OUT/display-dt-nodes.txt"
mount > "$OUT/mount.txt"
df -h > "$OUT/df.txt"
if dmesg > "$OUT/dmesg-full.txt" 2> "$OUT/dmesg-error.txt"; then
    grep -Ei 'drm|simpledrm|msm|dpu|dsi|phy|panel|ili9881|iommu|clock|clk|pll|rcg|TBX505X_TRACE|CMD_DMA_DONE|timeout|vblank|frame' "$OUT/dmesg-full.txt" > "$OUT/dmesg-display-focus.txt" || :
fi
if command -v journalctl >/dev/null 2>&1; then journalctl -k -b -n 2000 > "$OUT/journal-kernel-last2000.txt" 2>&1 || :; fi
if [ -r /sys/kernel/debug/clk/clk_summary ]; then head -n 350 /sys/kernel/debug/clk/clk_summary > "$OUT/clk-summary-first350.txt" 2>&1 || :; fi
printf 'CAPTURE_DIR=%s\n' "$OUT"
