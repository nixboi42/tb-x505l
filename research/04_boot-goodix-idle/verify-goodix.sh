#!/bin/sh
set -eu
export WAYLAND_DISPLAY=wayland-0
test "$(cat /sys/module/goodix_ts/srcversion)" = FDC28AEB9A3C326B276F2FD
journalctl -b -k -q -g 'Goodix IRQ follows panel power' | grep 'Goodix IRQ'
line=$(awk '/gt9110/{print $1}' /proc/interrupts)

test -n "$line"
irq() { awk '/gt9110/{print $2+$3+$4+$5}' /proc/interrupts; }
initial=$(wlopm)
case "$initial" in
 "DSI-1 on") mode=on;;
 "DSI-1 off") mode=off;;
 *) exit 1;;
esac
trap 'wlopm --"$mode" DSI-1' EXIT
trap 'exit 1' HUP INT TERM
for i in 1 2 3; do
 wlopm --on DSI-1
 sleep 4
 test "$(wlopm)" = 'DSI-1 on'
 wlopm --off DSI-1
 sleep 1
 test "$(wlopm)" = 'DSI-1 off'
 first=$(irq)
 sleep 10
 last=$(irq)
 echo "cycle $i: off IRQ $first -> $last"
 test "$first" = "$last"
done
journalctl -b -k -q -g 'Goodix.*Error' | awk 'END {print NR,"Goodix errors this boot";exit (NR>0)}'
cat /sys/class/net/wlan0/operstate /sys/devices/system/cpu/cpufreq/policy*/scaling_max_freq /sys/class/power_supply/battery/status
