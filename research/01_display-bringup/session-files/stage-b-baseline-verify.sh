#!/bin/sh
set -u

PKG=/root/tbx505x-display-probe-02
STATE=$PKG/state/stage-b-baseline
OUT=$STATE/postboot
RELEASE=7.1.3-msm89x7
EXPECTED_DTB=4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d
EXPECTED_CONF=9089c6d380235d069ac6a919c0af95e59d335b0e676ec605e6bc220ef36a95e2
EXPECTED_INITRAMFS=9e28c0e0f3f8c121fcb03758c53ab0178a28c09505ab9690fbe0eae235e9af66
EXPECTED_KERNEL=a9bdef0b8aeb80231576b4859bd80d2fb7a7e0387bb594111309b4cfa5f7022d
EXPECTED_STOCK=f1e33bf16e6a35e945ff2bf205817f014208f94598d93600d4c27df8b5ef0637
NEW=modprobe.blacklist=msm,ubwc_config
OLD=module_blacklist=msm,ubwc_config
errors=0

pass() { printf 'PASS: %s\n' "$*"; }
fail() { printf 'FAIL: %s\n' "$*" >&2; errors=$((errors + 1)); }
hash() { sha256sum "$1" | awk '{print $1}'; }
loaded() { grep -Eq "^$1[[:space:]]" /proc/modules; }
node_value() { tr -d '\000' < "$1"; }
node_has() { tr '\000' '\n' < "$1/compatible" | grep -Fxq "$2"; }

[ "$(id -u)" = 0 ] || { echo 'FAIL: root required' >&2; exit 1; }
[ -d "$STATE" ] || { echo 'FAIL: Stage B baseline state missing' >&2; exit 1; }
[ -f "$STATE/installed.flag" ] || { echo 'FAIL: installed marker missing' >&2; exit 1; }
[ ! -e "$OUT" ] || { echo 'FAIL: postboot evidence directory already exists' >&2; exit 1; }
mkdir "$OUT"

date -Iseconds > "$OUT/date.txt"
uptime > "$OUT/uptime.txt"
uname -a > "$OUT/uname.txt"
cat /proc/cmdline > "$OUT/cmdline.txt"
cat /proc/sys/kernel/random/boot_id > "$OUT/boot-id.txt"
cat /sys/module/kernel/parameters/module_blacklist > "$OUT/kernel-module-blacklist.txt"
cat /proc/modules > "$OUT/proc-modules.txt"
lsmod > "$OUT/lsmod.txt"
ls -la /dev/dri > "$OUT/dev-dri.txt" 2>&1 || true
ls -lR /sys/class/drm > "$OUT/sys-class-drm.txt" 2>&1 || true
readlink /sys/class/drm/card0/device/driver > "$OUT/card0-driver.txt" 2>&1 || true
cat /boot/extlinux/extlinux.conf > "$OUT/extlinux.conf"
cat /etc/modprobe.d/tbx505x-display-probe-02.conf > "$OUT/rootfs-blacklist.conf"
modprobe -c > "$OUT/modprobe-showconfig.txt" 2>&1 || true
sha256sum \
    /boot/vmlinuz \
    /boot/initramfs \
    /boot/sdm429-lenovo-tbx505x.dtb \
    "$PKG/state/stage-a/stock.dtb" > "$OUT/boot-artifacts.sha256"
find "/lib/modules/$RELEASE" -type f -exec sha256sum {} + | sort > "$OUT/lib-modules.sha256"
dmesg > "$OUT/dmesg-full.txt"
grep -Ei 'drm|simpledrm|msm|ubwc|mdss|dsi|phy|panel|module.*blacklist|blacklisted|failed|error|warning' "$OUT/dmesg-full.txt" > "$OUT/dmesg-display-focus.txt" || true
journalctl -b --no-pager -o short-monotonic > "$OUT/journal-full.txt" 2>&1 || true
grep -Ei 'kmod|modprobe|blacklist|msm|ubwc' "$OUT/journal-full.txt" > "$OUT/journal-module-focus.txt" || true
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

[ "$(uname -r)" = "$RELEASE" ] && pass 'kernel release unchanged' || fail 'kernel release mismatch'
[ "$(uname -m)" = aarch64 ] && pass 'architecture aarch64' || fail 'architecture mismatch'
[ "$(hash /boot/sdm429-lenovo-tbx505x.dtb)" = "$EXPECTED_DTB" ] && pass 'reviewed DTB remains active' || fail 'reviewed DTB mismatch'
[ "$(hash /boot/extlinux/extlinux.conf)" = "$EXPECTED_CONF" ] && pass 'extlinux matches verified candidate' || fail 'extlinux hash mismatch'
[ "$(hash /boot/initramfs)" = "$EXPECTED_INITRAMFS" ] && pass 'initramfs unchanged' || fail 'initramfs changed'
[ "$(hash /boot/vmlinuz)" = "$EXPECTED_KERNEL" ] && pass 'kernel file unchanged' || fail 'kernel file changed'
[ "$(hash "$PKG/state/stage-a/stock.dtb")" = "$EXPECTED_STOCK" ] && pass 'stock DTB backup retained' || fail 'stock DTB backup mismatch'
[ "$(grep -Fo "$NEW" /proc/cmdline | wc -l)" = 1 ] && pass 'kmod blacklist present exactly once' || fail 'kmod blacklist missing or duplicated'
[ "$(grep -Fo "$OLD" /proc/cmdline | wc -l)" = 0 ] && pass 'kernel module blacklist token absent' || fail 'kernel module blacklist token remains'
[ -z "$(cat /sys/module/kernel/parameters/module_blacklist)" ] && pass 'kernel module_blacklist value empty' || fail 'kernel module_blacklist value is nonempty'
grep -Fxq 'blacklist msm' "$OUT/modprobe-showconfig.txt" && pass 'kmod configuration blacklists msm' || fail 'kmod configuration does not blacklist msm'
grep -Fxq 'blacklist ubwc_config' "$OUT/modprobe-showconfig.txt" && pass 'kmod configuration blacklists ubwc_config' || fail 'kmod configuration does not blacklist ubwc_config'
if loaded msm; then fail 'msm is loaded'; else pass 'msm absent'; fi
if loaded ubwc_config; then fail 'ubwc_config is loaded'; else pass 'ubwc_config absent'; fi
if loaded panel_inx_ili9881c_800p; then fail 'custom panel is loaded'; else pass 'custom panel absent'; fi
[ ! -d /sys/module/msm ] && pass '/sys/module/msm absent' || fail '/sys/module/msm present'
[ ! -d /sys/module/ubwc_config ] && pass '/sys/module/ubwc_config absent' || fail '/sys/module/ubwc_config present'
[ -e /dev/dri/card0 ] && pass 'card0 present' || fail 'card0 absent'
case "$(readlink /sys/class/drm/card0/device/driver 2>/dev/null || true)" in
    *simple-framebuffer*|*simpledrm*) pass 'card0 remains simpledrm/simple-framebuffer' ;;
    *) fail 'card0 simpledrm binding not proven' ;;
esac
node_has /proc/device-tree/soc@0/display-subsystem@1a00000 qcom,mdss && pass 'MDSS node present' || fail 'MDSS node missing'
[ "$(node_value /proc/device-tree/soc@0/display-subsystem@1a00000/status)" = okay ] && pass 'MDSS node okay' || fail 'MDSS node not okay'
node_has /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000 qcom,mdss-dsi-ctrl && pass 'DSI node present' || fail 'DSI node missing'
[ "$(node_value /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000/status)" = okay ] && pass 'DSI node okay' || fail 'DSI node not okay'
node_has /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000/panel@0 inx,ili9881c-800p && pass 'INX panel node present' || fail 'INX panel node missing'
node_has /proc/device-tree/soc@0/display-subsystem@1a00000/phy@1a94400 qcom,dsi-phy-12nm && pass 'custom 12 nm PHY node present' || fail 'custom 12 nm PHY node missing'
[ "$(node_value /proc/device-tree/soc@0/display-subsystem@1a00000/phy@1a94400/status)" = okay ] && pass 'custom PHY node okay' || fail 'custom PHY node not okay'
node_has /proc/device-tree/chosen/framebuffer@90001000 simple-framebuffer && pass 'simple-framebuffer node present' || fail 'simple-framebuffer node missing'
if grep -Fq 'msm-mdss 1a00000.display-subsystem' "$OUT/dmesg-full.txt"; then fail 'stock msm-mdss probe occurred'; else pass 'stock msm-mdss probe absent'; fi
if grep -Fq 'probe with driver msm-mdss failed with error -22' "$OUT/dmesg-full.txt"; then fail 'previous stock MSM -22 occurred'; else pass 'previous stock MSM -22 absent'; fi
grep -Fq 'Initialized simpledrm' "$OUT/dmesg-full.txt" && pass 'simpledrm initialization present' || fail 'simpledrm initialization missing'
cmp -s "$STATE/lib-modules.before.sha256" "$OUT/lib-modules.sha256" && pass '/lib/modules unchanged' || fail '/lib/modules changed'
[ "$(cat "$STATE/boot-id.before")" != "$(cat "$OUT/boot-id.txt")" ] && pass 'reboot proven by boot ID' || fail 'boot ID did not change'
[ "$(cat /etc/modprobe.d/tbx505x-display-probe-02.conf)" = 'blacklist msm' ] && pass 'rootfs blacklist file unchanged' || fail 'rootfs blacklist file changed'

if [ "$errors" -eq 0 ]; then
    printf 'STAGE_B_BASELINE_PASS\n' | tee "$STATE/verdict.txt"
    exit 0
fi
printf 'STAGE_B_BASELINE_FAIL\n' | tee "$STATE/verdict.txt"
exit 1
