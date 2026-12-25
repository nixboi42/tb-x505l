#!/bin/sh
# Guarded first and only native MSM insertion for the verified clean boot.
set -u
PKG=/root/tbx505x-display-probe-02-native-01
STATE=$PKG/state/native-stage-b-01
CAPTURE=/home/user/native-stage-b-capture-01.sh
EXPECTED_BOOT=<UUID>
EXPECTED_MSM=0f7f12dda7d5d8861771b8a9571acf7a59c44d2faae69ba4d232641f7f1b19c3
EXPECTED_DTB=4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d
loaded() { grep -Eq "^$1[[:space:]]" /proc/modules; }
hash_is() { [ "$(sha256sum "$1" | cut -d ' ' -f 1)" = "$2" ]; }
event() { printf '%s uptime=%s %s\n' "$(date -Iseconds)" "$(cut -d ' ' -f 1 /proc/uptime)" "$*" | tee -a "$STATE/events.log"; }
stop() { event "STOP BEFORE MSM: $*"; exit 1; }
[ "$(id -u)" = 0 ] || exit 1
[ -d "$STATE" ] || exit 1
[ -f "$CAPTURE" ] || stop 'snapshot helper absent'
[ ! -e "$STATE/msm-attempted.flag" ] || stop 'attempt flag exists'
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$EXPECTED_BOOT" ] || stop 'boot ID changed'
[ "$(uname -r)" = 7.1.3-msm89x7 ] || stop 'kernel changed'
[ "$(uname -m)" = aarch64 ] || stop 'architecture changed'
hash_is /boot/sdm429-lenovo-tbx505x.dtb "$EXPECTED_DTB" || stop 'DTB changed'
hash_is "$PKG/payload/modules/msm.ko" "$EXPECTED_MSM" || stop 'patched MSM hash mismatch'
[ "$(awk '{for(i=1;i<=NF;i++)if($i=="modprobe.blacklist=msm,ubwc_config")n++}END{print n+0}' /proc/cmdline)" = 1 ] || stop 'kmod blacklist changed'
[ "$(awk '{for(i=1;i<=NF;i++)if($i=="module_blacklist=msm,ubwc_config")n++}END{print n+0}' /proc/cmdline)" = 0 ] || stop 'kernel blacklist returned'
case "$(cat /sys/module/kernel/parameters/module_blacklist)" in ''|'(null)') : ;; *) stop 'kernel blacklist active' ;; esac
loaded ubwc_config || stop 'custom UBWC absent'
loaded panel_inx_ili9881c_800p || stop 'custom panel absent'
loaded msm && stop 'MSM already loaded'
[ -e /dev/dri/card0 ] || stop 'card0 absent'
case "$(readlink /sys/class/drm/card0/device/driver 2>/dev/null || true)" in *simple-framebuffer*|*simpledrm*) : ;; *) stop 'simpledrm binding absent' ;; esac
[ -f "$STATE/logger-confirmed.flag" ] || stop 'off-tablet logger not confirmed'
[ -f "$STATE/final-pre-msm/capture-complete.txt" ] || stop 'final pre-MSM capture incomplete'
event 'final guard passed'
(
    set -C
    printf '%s\n' "$(date -Iseconds)" > "$STATE/msm-attempted.flag"
) || stop 'could not set one-attempt guard'
printf '<6>TBX505X_STAGE_B_01_MSM_INSERT_START\n' > /dev/kmsg
event "START insmod $PKG/payload/modules/msm.ko"
if insmod "$PKG/payload/modules/msm.ko" > "$STATE/msm-insmod-output.txt" 2>&1; then rc=0; else rc=$?; fi
event "END insmod msm rc=$rc"
printf '%s\n' "$rc" > "$STATE/msm-insmod.rc"
cat /proc/modules > "$STATE/modules-immediate-after-msm.txt"
dmesg > "$STATE/dmesg-immediate-after-msm.txt" 2>&1 || :
journalctl -k -b --no-pager -o short-monotonic > "$STATE/journal-immediate-after-msm.txt" 2>&1 || :
sh "$CAPTURE" "$STATE/post-msm" >> "$STATE/runner-capture-output.txt" 2>&1 || :
sleep 3
sh "$CAPTURE" "$STATE/post-msm-plus-3s" >> "$STATE/runner-capture-output.txt" 2>&1 || :
sync
event "ONE_NATIVE_MSM_INSERTION_COMPLETE rc=$rc; no retry, unload, or reboot"
exit "$rc"

