#!/bin/sh
# tbx505x-qg-probe.sh: READ-ONLY sampling of PMI632 QG (0x4800 block) registers for
# battery-telemetry-02 (coulomb counting / OCV anchor design). Never writes hardware,
# sysfs or debugfs. Reads the mainline regmap debugfs file (mode 0400, no write handler
# unless REGMAP_ALLOW_WRITE_DEBUGFS=y, which is checked and refused).
# Outside the QG block it reads only CHGR_STATUS1/2 (0x1006/7) and USBIN_INT_RT (0x1310),
# which the installed tbx505x_qg_ro module already reads every 5 s.
#
# Usage (root): sh tbx505x-qg-probe.sh [samples] [interval_s]   defaults 24 5, max 360 samples
set -eu
PATH=/usr/bin:/bin:/usr/sbin:/sbin
N=${1:-24}; T=${2:-5}
case "$N" in ''|*[!0-9]*) echo "bad samples"; exit 2;; esac
case "$T" in ''|*[!0-9]*) echo "bad interval"; exit 2;; esac
[ "$N" -ge 1 ] && [ "$N" -le 360 ] || { echo "samples 1..360"; exit 2; }
[ "$T" -ge 1 ] && [ "$T" -le 600 ] || { echo "interval 1..600"; exit 2; }
[ "$(id -u)" = 0 ] || { echo "run as root (debugfs is root-only)"; exit 2; }

if zcat /proc/config.gz 2>/dev/null | grep -q '^CONFIG_REGMAP_ALLOW_WRITE_DEBUGFS=y'; then
  echo "ABORT: kernel allows regmap debugfs writes; refusing"; exit 3
fi
R=/sys/kernel/debug/regmap/0-02/registers
[ -r "$R" ] || { echo "ABORT: $R missing"; exit 4; }
LW=9   # "%04x: %02x\n"
first=$(dd if="$R" bs=$LW skip=$((0x4804)) count=1 2>/dev/null)
[ "$first" = "4804: 0d" ] || { echo "ABORT: unexpected QG id line: '$first'"; exit 5; }

rd() { dd if="$R" bs=$LW skip=$(( $1 )) count=$(( $2 )) 2>/dev/null | sed 's/^....: //' | tr '\n' ' '; }

echo "### tbx505x-qg-probe date=$(date -Iseconds) boot_id=$(cat /proc/sys/kernel/random/boot_id) kernel=$(uname -r)"
echo "### static"
echo "ctl  4841-4843: $(rd 0x4841 3)"
echo "thr  484b-484c: $(rd 0x484B 2)"
echo "meas 4850-4867: $(rd 0x4850 24)"
echo "ocv  4870-487f: $(rd 0x4870 16)"
echo "sdam b168-b169: $(rd 0xB168 2) valid b146: $(rd 0xB146 1)"
echo "### series (t sts1-4 | int_rt latched | avgV avgI 4880-4887 | vacc iacc cnt 4888-488e | lastV lastI 48c0-48c3 | burst 48c6-7 | s3sleep 48cc-cd | chg 1006-7 usb 1310 | adc bat_id)"
A=/sys/bus/iio/devices/iio:device0
i=0
while [ $i -lt "$N" ]; do
  echo "$(cut -d' ' -f1 /proc/uptime) | $(rd 0x4808 4)| $(rd 0x4810 1)$(rd 0x4818 1)| $(rd 0x4880 8)| $(rd 0x4888 7)| $(rd 0x48C0 4)| $(rd 0x48C6 2)| $(rd 0x48CC 2)| $(rd 0x1006 2)$(rd 0x1310 1)| $(cat $A/in_temp_bat_id_input 2>/dev/null || echo -)"
  i=$((i+1)); [ $i -lt "$N" ] && sleep "$T"
done
echo "### fifo 4890-48af: $(rd 0x4890 32)"
echo "### done"
