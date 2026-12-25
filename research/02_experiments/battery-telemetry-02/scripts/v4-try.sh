#!/bin/sh
# Live, NON-persistent test of tbx505x_qg_ro v4. Run as root.
# Swaps the running v3 module for v4 until the next reboot. Nothing on disk changes:
# v3 stays installed in /lib/modules/7.1.3-msm89x7/extra and loads again at boot.
# Undo now:  sudo sh ~/battery-telemetry-02/v4-try.sh undo   (or just reboot)
set -eu
KREL=7.1.3-msm89x7
KO=/home/user/battery-telemetry-02/tbx505x_qg_ro_v4.ko
SUM=7ce9a4504f10511f0e64b781f97b868695fd6915a31b21cb937347dc6fa5c942
[ "$(id -u)" = 0 ] || { echo "run with sudo"; exit 1; }
[ "$(uname -r)" = "$KREL" ] || { echo "kernel is $(uname -r), expected $KREL"; exit 1; }

if [ "${1:-}" = undo ]; then
  rmmod tbx505x_qg_ro 2>/dev/null || true
  modprobe tbx505x_qg_ro
  echo "back on v3: $(modinfo -F filename tbx505x_qg_ro)"; ls /sys/class/power_supply
  exit 0
fi

echo "$SUM  $KO" | sha256sum -c -
rmmod tbx505x_qg_ro 2>/dev/null || true
if ! insmod "$KO"; then
  echo "v4 failed to load; restoring v3"; modprobe tbx505x_qg_ro; exit 1
fi
sleep 12
P=/sys/class/power_supply/battery
echo "## supplies: $(ls /sys/class/power_supply)"
for f in status capacity health voltage_now voltage_avg voltage_ocv current_now current_avg charge_now charge_full charge_counter time_to_empty_avg time_to_full_avg; do
  printf '%s=%s\n' "$f" "$(cat $P/$f 2>/dev/null || echo n/a)"
done
echo "usb online=$(cat /sys/class/power_supply/pmi632-usb/online)"
D=/sys/devices/platform/tbx505x-qg-ro
cat $D/soc_estimate $D/accum $D/charger_state
dmesg | grep -i tbx505x | tail -5
echo "### v4 running until reboot; undo with: sudo sh $0 undo"
