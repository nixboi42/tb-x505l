#!/bin/sh
ROOT=/root/tbx505x-display-probe-12-stock-phy
PKG=$ROOT/package
STATE=$ROOT/state/native-probe12-stock-phy
loaded() { grep -Eq "^$1[[:space:]]" /proc/modules; }
event() { printf '%s uptime=%s %s\n' "$(date -Iseconds)" "$(cut -d ' ' -f1 /proc/uptime)" "$*" | tee -a "$STATE/events.log"; }
stop() { event "STOP: $*"; exit 1; }
hash_is() { [ "$(sha256sum "$1" | cut -d ' ' -f1)" = "$2" ] || stop "hash $1"; }
guard() {
    [ "$(id -u)" = 0 ] || exit 1
    [ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ] || stop 'boot changed'
    [ ! -e "$STATE/msm-attempted.flag" ] || stop 'MSM already attempted'
    [ -f "$STATE/logger-confirmed.flag" ] || stop 'host logger not confirmed'
    loaded msm && stop 'MSM loaded'
    [ -c /dev/dri/card0 ] || stop 'card0 missing'
    case "$(readlink /sys/class/drm/card0/device/driver)" in *simple-framebuffer*|*simpledrm*) :;; *) stop 'simpledrm binding';; esac
}
