#!/bin/sh
# Install tbx505x_qg_ro (read-only battery telemetry, v3) to load at every boot. Run as root.
# Touches only: /lib/modules/7.1.3-msm89x7/extra/, depmod index files (backed up), /etc/modules-load.d/tbx505x-qg-ro.conf.
# Does NOT run mkinitfs/boot-deploy, does not touch /boot or the display DTB.
set -eu
KREL=7.1.3-msm89x7
SRC=/home/user/tbx505x_qg_ro_v3.ko
SUM=f82c166afaf12c7ba74294d2dbb035a6b7165bcb9b85fb250f6eaa9fc5a639c6
MD=/lib/modules/$KREL
BK=/root/tbx505x-qg-ro-backup-$(date +%Y%m%d-%H%M%S)
[ "$(id -u)" = 0 ] || { echo "run with sudo"; exit 1; }
[ "$(uname -r)" = "$KREL" ] || { echo "kernel is $(uname -r), expected $KREL"; exit 1; }
echo "$SUM  $SRC" | sha256sum -c -
mkdir -p "$BK"; cp -a "$MD"/modules.* "$BK"/; echo "depmod index backup: $BK"
install -d -m 0755 "$MD/extra"
install -o root -g root -m 0644 "$SRC" "$MD/extra/tbx505x_qg_ro.ko"
depmod -a "$KREL"
mkdir -p /etc/modules-load.d
echo tbx505x_qg_ro > /etc/modules-load.d/tbx505x-qg-ro.conf
echo "installed: $(modinfo -F filename tbx505x_qg_ro) srcversion=$(modinfo -F srcversion tbx505x_qg_ro)"
sha256sum "$MD/extra/tbx505x_qg_ro.ko" /etc/modules-load.d/tbx505x-qg-ro.conf /boot/sdm429-lenovo-tbx505x.dtb
echo OK
