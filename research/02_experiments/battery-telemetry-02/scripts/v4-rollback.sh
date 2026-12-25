#!/bin/sh
# Put tbx505x_qg_ro v3 back as the boot-time battery module. Run as root.
set -eu
KREL=7.1.3-msm89x7
V3SUM=f82c166afaf12c7ba74294d2dbb035a6b7165bcb9b85fb250f6eaa9fc5a639c6
MD=/lib/modules/$KREL
BK=/root/tbx505x-qg-ro-v3-backup
[ "$(id -u)" = 0 ] || { echo "run with sudo"; exit 1; }
echo "$V3SUM  $BK/tbx505x_qg_ro.ko" | sha256sum -c -
install -o root -g root -m 0644 "$BK/tbx505x_qg_ro.ko" "$MD/extra/tbx505x_qg_ro.ko"
depmod -a "$KREL"
rmmod tbx505x_qg_ro 2>/dev/null || true
modprobe tbx505x_qg_ro
echo "back on v3: $(sha256sum "$MD/extra/tbx505x_qg_ro.ko")"
