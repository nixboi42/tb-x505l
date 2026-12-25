#!/bin/sh
# Make tbx505x_qg_ro v4 the boot-time battery module (replaces v3 in place). Run as root.
# Touches only /lib/modules/7.1.3-msm89x7/extra/tbx505x_qg_ro.ko and the depmod index (both backed up).
# /etc/modules-load.d/tbx505x-qg-ro.conf stays as it is. No mkinitfs/boot-deploy, /boot untouched.
# Undo: sudo sh ~/battery-telemetry-02/v4-rollback.sh   (puts v3 back)
set -eu
KREL=7.1.3-msm89x7
SRC=/home/user/battery-telemetry-02/tbx505x_qg_ro_v4.ko
SUM=a7ce0a7d155c404e0bbfd5445062f34ed1ec9c91f318837823ab168c61079e96
V3SUM=f82c166afaf12c7ba74294d2dbb035a6b7165bcb9b85fb250f6eaa9fc5a639c6
MD=/lib/modules/$KREL
DST=$MD/extra/tbx505x_qg_ro.ko
BK=/root/tbx505x-qg-ro-v3-backup
[ "$(id -u)" = 0 ] || { echo "run with sudo"; exit 1; }
[ "$(uname -r)" = "$KREL" ] || { echo "kernel is $(uname -r), expected $KREL"; exit 1; }
echo "$SUM  $SRC" | sha256sum -c -
mkdir -p "$BK"
if [ ! -e "$BK/tbx505x_qg_ro.ko" ]; then
  echo "$V3SUM  $DST" | sha256sum -c - || { echo "installed module is not v3; refusing"; exit 1; }
  cp -a "$DST" "$BK/tbx505x_qg_ro.ko"
  cp -a "$MD"/modules.* "$BK"/
fi
install -o root -g root -m 0644 "$SRC" "$DST"
depmod -a "$KREL"
# switch the running module now (same as v4-try.sh)
rmmod tbx505x_qg_ro 2>/dev/null || true
modprobe tbx505x_qg_ro
sleep 2
echo "installed: $(modinfo -F version tbx505x_qg_ro) $(modinfo -F filename tbx505x_qg_ro)"
sha256sum "$DST" "$BK/tbx505x_qg_ro.ko" /boot/sdm429-lenovo-tbx505x.dtb
ls /sys/class/power_supply
echo OK
