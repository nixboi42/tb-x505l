#!/bin/sh
set -eu
cd /sys/devices/system/cpu
snapshot() {
 cat online cpuidle/current_driver cpufreq/policy*/scaling_max_freq /sys/class/net/wlan0/operstate /sys/class/drm/card*-DSI-1/dpms
 for s in cpu*/cpuidle/state*; do
  [ -d "$s" ] || continue
  echo "$s $(cat "$s/name" "$s/usage" "$s/time" | xargs)"
 done
}
snapshot
(
cd /sys/class/power_supply/battery
for i in $(seq 1 30); do
 read -r v < voltage_now
 read -r a < current_now
 read -r status < status
 echo "$v $a $status"
 sleep 2
done
) | awk '$3!="Discharging"{bad++} {p=-$1*$2/1e12;sum+=p} END{if(bad || NR!=30) exit 1; print "60s mean battery W",sum/NR}'
snapshot
