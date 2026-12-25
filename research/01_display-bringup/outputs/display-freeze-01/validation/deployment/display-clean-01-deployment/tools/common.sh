#!/bin/sh
ROOT=/root/tbx505x-display-clean-01
PKG=$ROOT/package
: "${RUN_ID:?RUN_ID required}"
STATE=$ROOT/state/$RUN_ID
loaded() { grep -Eq "^$1[[:space:]]" /proc/modules; }
event() { printf '%s uptime=%s %s\n' "$(date -Iseconds)" "$(cut -d ' ' -f1 /proc/uptime)" "$*" | tee -a "$STATE/events.log"; }
stop() { event "STOP: $*"; exit 1; }
hash_is() { [ "$(sha256sum "$1" | cut -d ' ' -f1)" = "$2" ] || stop "hash $1"; }
guard_base() {
    [ "$(id -u)" = 0 ] || exit 1
    [ -d "$STATE" ] || exit 1
    [ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ] || stop 'boot changed'
    [ ! -e "$STATE/msm-attempted.flag" ] || stop 'MSM already attempted in this boot'
    loaded msm && stop 'MSM already loaded'
    [ -c /dev/dri/card0 ] || stop 'simpledrm card0 missing'
    case "$(readlink /sys/class/drm/card0/device/driver)" in *simple-framebuffer*|*simpledrm*) :;; *) stop 'simpledrm binding';; esac
}
guard_load() {
    guard_base
    [ -f "$STATE/logger-confirmed.flag" ] || stop 'host logger not confirmed'
}
