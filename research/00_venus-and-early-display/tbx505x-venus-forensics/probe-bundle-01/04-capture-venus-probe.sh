#!/usr/bin/env bash
set -u

OUT_DIR=${OUT_DIR:-/tmp/venus-probe-$(date +%Y%m%d-%H%M%S)}
mkdir -p "$OUT_DIR"
capture() { local name=$1; shift; "$@" >"$OUT_DIR/$name" 2>&1 || true; }

capture uname.txt uname -a
capture uptime.txt uptime
capture cmdline.txt sh -c 'cat /proc/cmdline'
capture modules.txt sh -c 'lsmod 2>/dev/null || cat /proc/modules'
capture video-media-devices.txt sh -c 'ls -l /dev/video* /dev/media* 2>/dev/null'
capture video4linux-sysfs.txt sh -c 'find /sys/class/video4linux -maxdepth 3 -type f -o -type l 2>/dev/null | sort | xargs -r -n1 sh -c '\''echo === "$0"; cat "$0" 2>/dev/null'\'''
capture media-sysfs.txt sh -c 'find /sys/class/media -maxdepth 3 -type f -o -type l 2>/dev/null | sort | xargs -r -n1 sh -c '\''echo === "$0"; cat "$0" 2>/dev/null'\'''
capture dmesg-filtered.txt sh -c 'dmesg 2>/dev/null | grep -Ei "venus|hfi|firmware|pas|scm|power|clock|iommu|smmu|fault|fsr|far|fsynr|abort|v4l2|video"'
capture venus-live-dt.txt sh -c 'find /sys/firmware/devicetree/base -iname "*venus*" -o -iname "*reserved*" 2>/dev/null | sort'
capture reserved-memory-live.txt sh -c 'find /sys/firmware/devicetree/base/reserved-memory -maxdepth 2 -type f 2>/dev/null -print -exec sh -c '\''echo --- "$1"; xxd -g1 "$1"'\'' _ {} \;'
capture iomem.txt sh -c 'cat /proc/iomem'
capture firmware-state.txt sh -c 'for f in /lib/firmware/venus.mdt /lib/firmware/venus.b0?; do [ -f "$f" ] && { stat -c "%a %s %n" "$f"; sha256sum "$f"; }; done'

printf 'probe capture: %s\n' "$OUT_DIR"
