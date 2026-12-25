#!/bin/sh
set -eu

STATE=/root/tbx505x-display-probe-02/state/stage-a2
ARCHIVE=/home/user/tbx505x-stage-a2-final-evidence.tar.gz

[ "$(id -u)" = 0 ] || { echo 'root required' >&2; exit 1; }
[ -f "$STATE/verdict.txt" ] || { echo 'Stage A2 verdict missing' >&2; exit 1; }
[ ! -e "$ARCHIVE" ] || { echo 'final evidence archive already exists' >&2; exit 1; }

echo VERDICT
cat "$STATE/verdict.txt"
echo IDENTITIES
sha256sum \
    /boot/extlinux/extlinux.conf \
    "$STATE/extlinux.conf.before" \
    /boot/sdm429-lenovo-tbx505x.dtb \
    /root/tbx505x-display-probe-02/state/stage-a/stock.dtb
echo EXTLINUX
grep -En '^[[:space:]]*(fdt|append)[[:space:]]' /boot/extlinux/extlinux.conf
echo MODULES
grep -E '^(msm|ubwc_config)[[:space:]]' /proc/modules || true
echo DRM
ls -l /dev/dri/card0
readlink /sys/class/drm/card0/device/driver
echo BLACKLIST_REJECTIONS
grep -Ei 'module.*blacklist|blacklisted|operation not permitted|eperm' "$STATE/postboot/dmesg-full.txt" || true
echo SIMPLEDRM
grep -Ei 'simpledrm|simple-framebuffer' "$STATE/postboot/dmesg-full.txt" || true
echo OLD_MSM_MDSS_MINUS_22_COUNT
grep -Fc 'msm-mdss 1a00000.display-subsystem: probe with driver msm-mdss failed with error -22' "$STATE/postboot/dmesg-full.txt" || true
echo DEPENDENCY_CYCLE_WARNINGS
grep -Ei 'fixed dependency cycle|dependency cycle' "$STATE/postboot/dmesg-full.txt" || true

tar -C /root/tbx505x-display-probe-02 -czf "$ARCHIVE" \
    state/stage-a2 \
    state/stage-a/stock.dtb
chown kerem:kerem "$ARCHIVE"
echo FINAL_ARCHIVE
sha256sum "$ARCHIVE"
