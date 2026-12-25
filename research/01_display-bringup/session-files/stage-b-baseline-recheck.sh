#!/bin/sh
set -u

PKG=/root/tbx505x-display-probe-02
STATE=$PKG/state/stage-b-baseline
FIRST=$STATE/postboot
OUT=$STATE/postboot-recheck
RELEASE=7.1.3-msm89x7
EXPECTED_DTB=4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d
EXPECTED_CONF=9089c6d380235d069ac6a919c0af95e59d335b0e676ec605e6bc220ef36a95e2
EXPECTED_INITRAMFS=9e28c0e0f3f8c121fcb03758c53ab0178a28c09505ab9690fbe0eae235e9af66
EXPECTED_KERNEL=a9bdef0b8aeb80231576b4859bd80d2fb7a7e0387bb594111309b4cfa5f7022d
NEW=modprobe.blacklist=msm,ubwc_config
OLD=module_blacklist=msm,ubwc_config
errors=0

pass() { printf 'PASS: %s\n' "$*"; }
fail() { printf 'FAIL: %s\n' "$*" >&2; errors=$((errors + 1)); }
hash() { sha256sum "$1" | awk '{print $1}'; }
loaded() { grep -Eq "^$1[[:space:]]" /proc/modules; }

[ "$(id -u)" = 0 ] || { echo 'FAIL: root required' >&2; exit 1; }
[ -d "$FIRST" ] || { echo 'FAIL: first-pass evidence missing' >&2; exit 1; }
[ "$(cat "$STATE/verdict.txt")" = STAGE_B_BASELINE_FAIL ] || { echo 'FAIL: first-pass verdict is not the preserved false-negative' >&2; exit 1; }
[ ! -e "$OUT" ] || { echo 'FAIL: non-overwriting recheck directory already exists' >&2; exit 1; }
[ ! -e "$STATE/verdict-final.txt" ] || { echo 'FAIL: final verdict already exists' >&2; exit 1; }
mkdir "$OUT"

date -Iseconds > "$OUT/date.txt"
cat /proc/cmdline > "$OUT/cmdline.txt"
cat /proc/sys/kernel/random/boot_id > "$OUT/boot-id.txt"
cat /sys/module/kernel/parameters/module_blacklist > "$OUT/kernel-module-blacklist.txt"
cat /proc/modules > "$OUT/proc-modules.txt"
sha256sum /boot/extlinux/extlinux.conf /boot/vmlinuz /boot/initramfs /boot/sdm429-lenovo-tbx505x.dtb > "$OUT/live-artifacts.sha256"
find "/lib/modules/$RELEASE" -type f -exec sha256sum {} + | sort > "$OUT/lib-modules.sha256"
cat > "$OUT/false-negative-explanation.txt" <<'EOF'
The first-pass verifier incorrectly required an empty sysfs read for the unset
char-pointer core parameter. In this exact kernel, param_get_charp() formats the
NULL pointer with "%s"; the kernel formatter renders it as "(null)". The exact
/proc/cmdline contains no module_blacklist token, so "(null)" is the unset state,
not an active blacklist value. The original first-pass verdict is preserved.
EOF

[ "$(uname -r)" = "$RELEASE" ] && pass 'kernel release unchanged' || fail 'kernel release mismatch'
[ "$(uname -m)" = aarch64 ] && pass 'architecture aarch64' || fail 'architecture mismatch'
[ "$(hash /boot/sdm429-lenovo-tbx505x.dtb)" = "$EXPECTED_DTB" ] && pass 'reviewed DTB remains active' || fail 'reviewed DTB mismatch'
[ "$(hash /boot/extlinux/extlinux.conf)" = "$EXPECTED_CONF" ] && pass 'extlinux candidate remains installed' || fail 'extlinux mismatch'
[ "$(hash /boot/initramfs)" = "$EXPECTED_INITRAMFS" ] && pass 'initramfs unchanged' || fail 'initramfs changed'
[ "$(hash /boot/vmlinuz)" = "$EXPECTED_KERNEL" ] && pass 'kernel file unchanged' || fail 'kernel file changed'
[ "$(grep -Fo "$NEW" /proc/cmdline | wc -l)" = 1 ] && pass 'kmod blacklist present exactly once' || fail 'kmod blacklist missing or duplicated'
[ "$(grep -Fo "$OLD" /proc/cmdline | wc -l)" = 0 ] && pass 'kernel blacklist token absent' || fail 'kernel blacklist token remains'
[ "$(cat /sys/module/kernel/parameters/module_blacklist)" = '(null)' ] && pass 'kernel module_blacklist is unset (sysfs renders NULL as (null))' || fail 'unexpected kernel module_blacklist representation'
if loaded msm; then fail 'msm loaded'; else pass 'msm absent'; fi
if loaded ubwc_config; then fail 'ubwc_config loaded'; else pass 'ubwc_config absent'; fi
if loaded panel_inx_ili9881c_800p; then fail 'custom panel loaded'; else pass 'custom panel absent'; fi
[ -e /dev/dri/card0 ] && pass 'card0 present' || fail 'card0 absent'
case "$(readlink /sys/class/drm/card0/device/driver 2>/dev/null || true)" in
    *simple-framebuffer*|*simpledrm*) pass 'card0 remains simpledrm/simple-framebuffer' ;;
    *) fail 'simpledrm binding missing' ;;
esac
grep -Fq 'msm-mdss 1a00000.display-subsystem' "$FIRST/dmesg-full.txt" && fail 'stock msm-mdss probe occurred' || pass 'stock msm-mdss probe absent'
grep -Fq 'probe with driver msm-mdss failed with error -22' "$FIRST/dmesg-full.txt" && fail 'stock MSM -22 occurred' || pass 'stock MSM -22 absent'
grep -Fq 'Initialized simpledrm' "$FIRST/dmesg-full.txt" && pass 'simpledrm initialization present' || fail 'simpledrm initialization missing'
cmp -s "$STATE/lib-modules.before.sha256" "$OUT/lib-modules.sha256" && pass '/lib/modules unchanged' || fail '/lib/modules changed'
[ "$(cat "$FIRST/boot-id.txt")" = "$(cat "$OUT/boot-id.txt")" ] && pass 'recheck is same verified boot' || fail 'boot changed during recheck'
[ "$(cat "$STATE/boot-id.before")" != "$(cat "$OUT/boot-id.txt")" ] && pass 'authorized reboot remains proven' || fail 'reboot not proven'

if [ "$errors" -eq 0 ]; then
    printf 'STAGE_B_BASELINE_PASS\n' | tee "$STATE/verdict-final.txt"
    exit 0
fi
printf 'STAGE_B_BASELINE_FAIL\n' | tee "$STATE/verdict-final.txt"
exit 1
