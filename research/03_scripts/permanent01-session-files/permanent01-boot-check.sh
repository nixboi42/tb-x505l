#!/bin/sh
set -eu
printf 'AUTOMATIC_BOOT_CHECK '; date -Iseconds
printf 'BOOT_ID='; cat /proc/sys/kernel/random/boot_id
uname -r; uname -m; cat /proc/cmdline
! grep -q 'modprobe.blacklist=msm,ubwc_config\|module_blacklist=msm,ubwc_config' /proc/cmdline
test "$(uname -r)" = 7.1.3-msm89x7
test "$(sha256sum /boot/vmlinuz | cut -d' ' -f1)" = a9bdef0b8aeb80231576b4859bd80d2fb7a7e0387bb594111309b4cfa5f7022d
test "$(sha256sum /boot/initramfs | cut -d' ' -f1)" = bddce4ef553fdfe15e1d2f98b933edb16880c660bd2371a5b7f03d4916648d54
test "$(sha256sum /boot/extlinux/extlinux.conf | cut -d' ' -f1)" = d7c10e0534548af23d1c9b237b8b46137834793d1148d709c7a798de01faaa5f
test "$(sha256sum /boot/sdm429-lenovo-tbx505x.dtb | cut -d' ' -f1)" = 4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d
printf '\nBOOT_HASHES\n'; sha256sum /boot/vmlinuz /boot/initramfs /boot/extlinux/extlinux.conf /boot/sdm429-lenovo-tbx505x.dtb
printf '\nDT_IDENTITY\n'; tr '\0' '\n' < /sys/firmware/devicetree/base/compatible; tr '\0' '\n' < /sys/firmware/devicetree/base/model
printf '\nMODULES\n'; cat /proc/modules; lsmod
for n in msm ubwc_config panel_inx_ili9881c_800p; do
 test -d "/sys/module/$n"; printf '\nMODULE_IDENTITY %s\n' "$n"
 f=$(modinfo -n "$n"); echo "$f"; zstd -dc "$f" | sha256sum
 modinfo -F srcversion "$n"; cat "/sys/module/$n/srcversion" 2>/dev/null || :
 for s in /sys/module/"$n"/notes/.note* /sys/module/"$n"/notes/*; do [ ! -f "$s" ] || { sha256sum "$s"; od -An -tx1 "$s"; }; done
done
printf '\nDRM_NODES\n'; ls -l /dev/dri /sys/class/drm
test -e /dev/dri/renderD128
for f in /sys/class/drm/card*/device/driver /sys/class/drm/card*/device/driver/module; do [ ! -e "$f" ] || readlink -f "$f"; done
for f in /sys/class/drm/card*-*/status /sys/class/drm/card*-*/enabled /sys/class/drm/card*-*/modes; do [ ! -f "$f" ] || { echo "$f"; cat "$f"; }; done
printf '\nDRM_STATE\n'; for f in /sys/kernel/debug/dri/*/state; do [ ! -r "$f" ] || { echo "$f"; cat "$f"; }; done
printf '\nBACKLIGHT_STATE\n'; for d in /sys/class/backlight/*; do [ ! -d "$d" ] || { echo "$d"; for n in brightness actual_brightness max_brightness bl_power; do [ ! -f "$d/$n" ] || { printf '%s=' "$n"; cat "$d/$n"; }; done; }; done
printf '\nUI_PROCESSES\n'; ps -ef | grep -E 'phoc|phosh|plymouth' || :
printf '\nFULL_DMESG\n'; dmesg
echo 'AUTOMATIC_BOOT_TECHNICAL_CHECK_PASS; VISUAL_CONFIRMATION_REQUIRED'
