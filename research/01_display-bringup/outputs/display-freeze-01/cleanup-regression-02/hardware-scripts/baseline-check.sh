#!/bin/sh
set -eu
fail() { printf 'FRESH_DSI_VIDEO_BASELINE_FAIL: %s\n' "$*"; exit 1; }
hash_is() { [ "$(sha256sum "$1" | cut -d ' ' -f1)" = "$2" ] || fail "hash $1"; }
loaded() { grep -Eq "^$1[[:space:]]" /proc/modules; }
[ "$(id -u)" = 0 ] || fail root
date -Iseconds
boot=$(cat /proc/sys/kernel/random/boot_id)
printf 'FRESH_BOOT_ID=%s\n' "$boot"
[ "$boot" != <UUID> ] || fail 'pre-reboot boot reused'
[ "$(uname -r)" = 7.1.3-msm89x7 ] || fail release
[ "$(uname -m)" = aarch64 ] || fail architecture
uname -a
cat /proc/uptime /proc/cmdline
[ "$(awk '{for(i=1;i<=NF;i++)if($i=="modprobe.blacklist=msm,ubwc_config")n++}END{print n+0}' /proc/cmdline)" = 1 ] || fail 'kmod blacklist'
! grep -Eq '(^| )module_blacklist=' /proc/cmdline || fail 'kernel blacklist token'
case "$(cat /sys/module/kernel/parameters/module_blacklist)" in ''|'(null)') : ;; *) fail 'kernel blacklist set';; esac
hash_is /boot/extlinux/extlinux.conf 9089c6d380235d069ac6a919c0af95e59d335b0e676ec605e6bc220ef36a95e2
hash_is /boot/vmlinuz a9bdef0b8aeb80231576b4859bd80d2fb7a7e0387bb594111309b4cfa5f7022d
hash_is /boot/initramfs 9e28c0e0f3f8c121fcb03758c53ab0178a28c09505ab9690fbe0eae235e9af66
hash_is /boot/sdm429-lenovo-tbx505x.dtb 4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d
sha256sum /boot/extlinux/extlinux.conf /boot/vmlinuz /boot/initramfs /boot/sdm429-lenovo-tbx505x.dtb
for n in msm ubwc_config panel_inx_ili9881c_800p; do loaded "$n" && fail "$n loaded"; done
[ -c /dev/dri/card0 ] || fail card0
case "$(readlink /sys/class/drm/card0/device/driver)" in *simple-framebuffer*|*simpledrm*) : ;; *) fail driver;; esac
dmesg | grep -Fq 'Initialized simpledrm' || fail 'simpledrm init'
if dmesg | grep -Eq 'msm-mdss|msm_dpu.*bound|Initialized msm |probe with driver msm.*failed'; then fail 'stock MSM probe'; fi
before=/root/tbx505x-display-probe-02/state/stage-b-baseline/lib-modules.before.sha256
[ -s "$before" ] || fail 'original module tree inventory absent'
actual=$(find /lib/modules/7.1.3-msm89x7 -type f -exec sha256sum {} + | sort | sha256sum | cut -d ' ' -f1)
expected=$(sha256sum "$before" | cut -d ' ' -f1)
[ "$actual" = "$expected" ] || fail 'module tree changed'
printf 'MODULE_TREE_MANIFEST_SHA256=%s\n' "$actual"
find /lib/modules/7.1.3-msm89x7 -type f -exec sha256sum {} + | sort
cat /proc/modules
ls -la /dev/dri
ls -lR /sys/class/drm
readlink /sys/class/drm/card0/device/driver
for n in /proc/device-tree/soc@0/display-subsystem@1a00000 /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000 /proc/device-tree/soc@0/display-subsystem@1a00000/dsi@1a94000/panel@0 /proc/device-tree/soc@0/display-subsystem@1a00000/phy@1a94400 /proc/device-tree/chosen/framebuffer@90001000; do
    printf '%s: ' "$n"
    [ -d "$n" ] || fail 'DT node absent'
    if [ -f "$n/status" ]; then status=$(tr -d '\000' < "$n/status"); [ "$status" = okay ] || fail 'DT disabled'; printf '%s ' "$status"; fi
    tr '\000' '\n' < "$n/compatible"
done
tr '\000' '\n' < /proc/device-tree/soc@0/display-subsystem@1a00000/display-controller@1a01000/compatible
dmesg
printf 'FRESH_DSI_VIDEO_BASELINE_PASS\n'
