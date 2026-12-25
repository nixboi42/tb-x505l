#!/bin/sh
set -u

STATE=/root/tbx505x-display-probe-02/state/stage-a2
OUT=$STATE/postboot
EXPECTED_RELEASE=7.1.3-msm89x7
EXPECTED_DTB=4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d
EXPECTED_CONF=e9a8ff2a2c63184fc6f558dc6fa6b5791262da6e72da191bdc7e25557fc4a8ce
EXPECTED_ARG=module_blacklist=msm,ubwc_config
errors=0

pass() { printf 'PASS: %s\n' "$*"; }
fail() { printf 'FAIL: %s\n' "$*" >&2; errors=$((errors + 1)); }
hash() { sha256sum "$1" | awk '{print $1}'; }
module_loaded() { grep -Eq "^$1[[:space:]]" /proc/modules; }
node_value() { tr -d '\000' < "$1"; }
node_has_compatible() { tr '\000' '\n' < "$1/compatible" | grep -Fxq "$2"; }

[ "$(id -u)" = 0 ] || { printf 'FAIL: root required\n' >&2; exit 1; }
[ -d "$STATE" ] || { printf 'FAIL: Stage A2 state missing\n' >&2; exit 1; }
[ ! -e "$OUT" ] || { printf 'FAIL: postboot evidence directory already exists\n' >&2; exit 1; }
mkdir "$OUT"

date -Iseconds > "$OUT/date.txt"
uptime > "$OUT/uptime.txt"
uname -a > "$OUT/uname.txt"
cat /proc/cmdline > "$OUT/cmdline.txt"
cat /proc/sys/kernel/random/boot_id > "$OUT/boot-id.txt"
cat /proc/modules > "$OUT/proc-modules.txt"
lsmod > "$OUT/lsmod.txt"
ls -la /dev/dri > "$OUT/dev-dri.txt" 2>&1 || true
ls -lR /sys/class/drm > "$OUT/sys-class-drm.txt" 2>&1 || true
readlink /sys/class/drm/card0/device/driver > "$OUT/card0-driver.txt" 2>&1 || true
cat /boot/extlinux/extlinux.conf > "$OUT/extlinux.conf"
cat /sys/module/kernel/parameters/module_blacklist > "$OUT/kernel-module-blacklist.txt"
cat /etc/modprobe.d/tbx505x-display-probe-02.conf > "$OUT/rootfs-blacklist.conf"
sha256sum /boot/vmlinuz /boot/initramfs /boot/sdm429-lenovo-tbx505x.dtb /root/tbx505x-display-probe-02/state/stage-a/stock.dtb > "$OUT/boot-artifacts.sha256"
find /lib/modules/7.1.3-msm89x7 -type f -exec sha256sum {} + | sort > "$OUT/lib-modules.sha256"
dmesg > "$OUT/dmesg-full.txt"
grep -Ei 'drm|simpledrm|msm|ubwc|dpu|dsi|phy|panel|ili9881|module.*blacklist|failed|error|warning' "$OUT/dmesg-full.txt" > "$OUT/dmesg-display-focus.txt" || true
journalctl -b --no-pager -o short-monotonic > "$OUT/journal-full.txt" 2>&1 || true
{
    for n in \
        /proc/device-tree/soc@0/display-subsystem@1a00000 \
        /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000 \
        /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000/panel@0 \
        /proc/device-tree/soc@0/display-subsystem@1a00000/phy@1a94400 \
        /proc/device-tree/chosen/framebuffer@90001000; do
        printf '%s\n' "$n"
        [ -r "$n/compatible" ] && tr '\000' '\n' < "$n/compatible"
        if [ -r "$n/status" ]; then node_value "$n/status"; printf '\n'; fi
    done
} > "$OUT/display-dt-nodes.txt"

[ "$(uname -r)" = "$EXPECTED_RELEASE" ] && pass 'kernel release unchanged' || fail 'kernel release changed'
[ "$(uname -m)" = aarch64 ] && pass 'architecture aarch64' || fail 'architecture changed'
[ "$(hash /boot/sdm429-lenovo-tbx505x.dtb)" = "$EXPECTED_DTB" ] && pass 'reviewed DTB remains active' || fail 'active DTB hash mismatch'
[ "$(hash /boot/extlinux/extlinux.conf)" = "$EXPECTED_CONF" ] && pass 'extlinux hash matches verified Stage A2 config' || fail 'extlinux hash mismatch'
[ "$(grep -Fo "$EXPECTED_ARG" /proc/cmdline | wc -l)" = 1 ] && pass 'kernel cmdline contains exact Stage A2 blacklist once' || fail 'kernel cmdline blacklist absent or duplicated'
[ "$(cat /sys/module/kernel/parameters/module_blacklist)" = msm,ubwc_config ] && pass 'kernel module_blacklist value active' || fail 'live kernel module_blacklist value differs'
if module_loaded msm; then fail 'msm is loaded'; else pass 'msm not loaded'; fi
if module_loaded ubwc_config; then fail 'ubwc_config is loaded'; else pass 'ubwc_config not loaded'; fi
[ ! -d /sys/module/msm ] && pass '/sys/module/msm absent' || fail '/sys/module/msm present'
[ ! -d /sys/module/ubwc_config ] && pass '/sys/module/ubwc_config absent' || fail '/sys/module/ubwc_config present'
[ -e /dev/dri/card0 ] && pass 'card0 present' || fail 'card0 absent'
case "$(readlink /sys/class/drm/card0/device/driver 2>/dev/null || true)" in
    *simple-framebuffer*|*simpledrm*) pass 'card0 remains simpledrm/simple-framebuffer' ;;
    *) fail 'card0 simpledrm binding not proven' ;;
esac
node_has_compatible /proc/device-tree/soc@0/display-subsystem@1a00000 qcom,mdss && pass 'MDSS node present' || fail 'MDSS node missing'
[ "$(node_value /proc/device-tree/soc@0/display-subsystem@1a00000/status)" = okay ] && pass 'MDSS node okay' || fail 'MDSS node not okay'
node_has_compatible /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000 qcom,mdss-dsi-ctrl && pass 'DSI node present' || fail 'DSI node missing'
[ "$(node_value /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000/status)" = okay ] && pass 'DSI node okay' || fail 'DSI node not okay'
node_has_compatible /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000/panel@0 inx,ili9881c-800p && pass 'INX panel node present' || fail 'INX panel node missing'
node_has_compatible /proc/device-tree/soc@0/display-subsystem@1a00000/phy@1a94400 qcom,dsi-phy-12nm && pass 'custom 12 nm PHY node present' || fail 'custom 12 nm PHY node missing'
[ "$(node_value /proc/device-tree/soc@0/display-subsystem@1a00000/phy@1a94400/status)" = okay ] && pass 'custom PHY node okay' || fail 'custom PHY node not okay'
node_has_compatible /proc/device-tree/chosen/framebuffer@90001000 simple-framebuffer && pass 'simple-framebuffer DT node present' || fail 'simple-framebuffer DT node missing'
if grep -Fq 'msm-mdss 1a00000.display-subsystem: probe with driver msm-mdss failed with error -22' "$OUT/dmesg-full.txt"; then
    fail 'previous msm-mdss -22 probe attempt is present'
else
    pass 'previous msm-mdss -22 probe attempt absent'
fi
grep -Fq 'Initialized simpledrm' "$OUT/dmesg-full.txt" && pass 'simpledrm initialization present in dmesg' || fail 'simpledrm initialization missing from dmesg'
cmp -s "$STATE/lib-modules.sha256.before" "$OUT/lib-modules.sha256" && pass '/lib/modules unchanged' || fail '/lib/modules changed'
[ "$(cat "$STATE/boot-id.before")" != "$(cat "$OUT/boot-id.txt")" ] && pass 'reboot proven by boot ID' || fail 'boot ID did not change'
[ "$(cat /etc/modprobe.d/tbx505x-display-probe-02.conf)" = 'blacklist msm' ] && pass 'rootfs MSM blacklist retained' || fail 'rootfs MSM blacklist changed'

if [ "$errors" -eq 0 ]; then
    printf 'STAGE_A2_PASS\n' | tee "$STATE/verdict.txt"
    exit 0
fi
printf 'STAGE_A2_FAIL\n' | tee "$STATE/verdict.txt"
exit 1
