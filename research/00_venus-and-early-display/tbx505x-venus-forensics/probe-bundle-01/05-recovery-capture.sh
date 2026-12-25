#!/usr/bin/env bash
set -u

OUT_DIR=${OUT_DIR:-/tmp/venus-recovery-$(date +%Y%m%d-%H%M%S)}
mkdir -p "$OUT_DIR"
capture() { local name=$1; shift; "$@" >"$OUT_DIR/$name" 2>&1 || true; }

capture uname.txt uname -a
capture uptime.txt uptime
capture cmdline.txt sh -c 'cat /proc/cmdline'
capture current-dmesg.txt sh -c 'dmesg 2>/dev/null'
capture current-dmesg-filtered.txt sh -c 'dmesg 2>/dev/null | grep -Ei "panic|oops|venus|hfi|pas|scm|iommu|smmu|fsr|far|fsynr|abort|gdsc|power|clock|firmware|v4l2"'
capture previous-kernel-journal.txt sh -c 'command -v journalctl >/dev/null 2>&1 && journalctl -k -b -1 --no-pager || true'
capture previous-kernel-filtered.txt sh -c 'command -v journalctl >/dev/null 2>&1 && journalctl -k -b -1 --no-pager | grep -Ei "panic|oops|venus|hfi|pas|scm|iommu|smmu|fsr|far|fsynr|abort|gdsc|power|clock|firmware|v4l2" || true'
capture pstore-files.txt sh -c 'find /sys/fs/pstore /var/lib/systemd/pstore -maxdepth 2 -type f -print 2>/dev/null'
capture pstore-content.txt sh -c 'for f in /sys/fs/pstore/* /var/lib/systemd/pstore/*; do [ -f "$f" ] && { echo "===== $f"; sed -n "1,240p" "$f"; }; done'
capture modules.txt sh -c 'lsmod 2>/dev/null || cat /proc/modules'
capture video-media-devices.txt sh -c 'ls -l /dev/video* /dev/media* 2>/dev/null'

printf 'recovery capture: %s\n' "$OUT_DIR"
