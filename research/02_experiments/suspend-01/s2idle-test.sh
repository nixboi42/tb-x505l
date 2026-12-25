#!/bin/sh
# TB-X505X s2idle test, step 1: kernel-only suspend with RTC auto-wake.
# Changes nothing persistent. It does not touch DTB, modules, logind or the session.
#
#   sh  ~/suspend-test/s2idle-test.sh            read-only preflight (no root needed)
#   sudo sh ~/suspend-test/s2idle-test.sh rtc 20 suspend for 20 s, RTC wakes it
#
# The rtc run detaches itself with systemd-run, so it survives the SSH drop.
# Log: /home/user/suspend-test/logs/<time>.log (owned by kerem afterwards)
set -u
D=/home/user/suspend-test
mode=${1:-check}
secs=${2:-20}

pre() {
  ok=1
  [ "$(uname -r)" = 7.1.3-msm89x7 ] || { echo "FAIL kernel $(uname -r)"; ok=0; }
  grep -q '\[s2idle\]' /sys/power/mem_sleep || { echo "FAIL mem_sleep: $(cat /sys/power/mem_sleep)"; ok=0; }
  [ -w /sys/class/rtc/rtc0/wakealarm ] || [ "$(id -u)" != 0 ] || { echo "FAIL rtc0 wakealarm"; ok=0; }
  [ "$(cat /sys/class/wakeup/*/name 2>/dev/null | grep -c rtc@6000)" = 1 ] || { echo "FAIL rtc not a wakeup source"; ok=0; }
  dtb=$(sha256sum /boot/sdm429-lenovo-tbx505x.dtb | cut -c1-64)
  [ "$dtb" = d19a11a0e5965b0cb00ee2761d38a95bbb7bb2c115e2ed2745760c7a98385403 ] || { echo "FAIL DTB $dtb"; ok=0; }
  case $secs in ''|*[!0-9]*) echo "FAIL secs"; ok=0;; esac
  [ "$secs" -ge 10 ] 2>/dev/null && [ "$secs" -le 300 ] || { echo "FAIL secs must be 10..300"; ok=0; }
  echo "preflight: ok=$ok kernel=$(uname -r) mem_sleep=$(cat /sys/power/mem_sleep) dtb=${dtb%${dtb#????????}}"
  [ $ok = 1 ]
}

clocks() { python3 -c 'import time;print("%.3f %.3f"%(time.clock_gettime(time.CLOCK_BOOTTIME),time.clock_gettime(time.CLOCK_MONOTONIC)))'; }

snap() {
  echo "### $1 $(date '+%F %T')  clocks(boot mono)=$(clocks)"
  echo "-- suspend_stats"; for f in /sys/power/suspend_stats/*; do printf '%s=%s ' "${f##*/}" "$(cat $f)"; done; echo
  echo "-- wakeup_count $(cat /sys/power/wakeup_count)"
  echo "-- wakeup sources (name active event wakeup)"
  for w in /sys/class/wakeup/*; do echo "  $(cat $w/name) $(cat $w/active_count) $(cat $w/event_count) $(cat $w/wakeup_count)"; done
  echo "-- cpuidle (cpu state usage time s2idle_usage s2idle_time)"
  for s in /sys/devices/system/cpu/cpu*/cpuidle/state*; do
    echo "  ${s#/sys/devices/system/cpu/} $(cat $s/name) $(cat $s/usage) $(cat $s/time) $(cat $s/s2idle/usage 2>/dev/null) $(cat $s/s2idle/time 2>/dev/null)"
  done
  echo "-- qcom_stats"; for f in /sys/kernel/debug/qcom_stats/*; do [ -f "$f" ] && echo "  ${f##*/}: $(tr '\n' ' ' < $f)"; done 2>/dev/null
  echo "-- genpd"; cat /sys/kernel/debug/pm_genpd/pm_genpd_summary 2>/dev/null | head -40
  echo "-- battery $(cat /sys/class/power_supply/battery/voltage_now 2>/dev/null) uV $(cat /sys/class/power_supply/battery/current_now 2>/dev/null) uA $(cat /sys/class/power_supply/battery/status 2>/dev/null) $(cat /sys/class/power_supply/battery/capacity 2>/dev/null)%"
  echo "-- wlan0 $(cat /sys/class/net/wlan0/operstate 2>/dev/null)  $(ip -4 -o a show wlan0 2>/dev/null | awk '{print $4}')"
  echo "-- dsi $(cat /sys/class/drm/card*-DSI-1/dpms 2>/dev/null) bl=$(cat /sys/class/backlight/*/brightness 2>/dev/null) bl_power=$(cat /sys/class/backlight/*/bl_power 2>/dev/null)"
  echo "-- remoteproc"; for r in /sys/class/remoteproc/*; do echo "  $(cat $r/name) $(cat $r/state)"; done
  echo "-- modules $(lsmod | awk 'NR>1{print $1}' | sort | md5sum | cut -c1-12) count=$(lsmod | awk 'NR>1' | wc -l)"
  echo "-- irqs (non-zero, top 25)"; awk 'NR>1{s=0;for(i=2;i<=5;i++)s+=$i; if(s>0){$2=$3=$4=$5="";print s, $0}}' /proc/interrupts | sort -rn | head -25
}

run() {
  mkdir -p $D/logs
  log=$D/logs/s2idle-$(date +%Y%m%d-%H%M%S).log
  exec >"$log" 2>&1
  echo "s2idle test: rtc ${secs}s  script sha256 $(sha256sum "$0" | cut -c1-64)"
  pre || { echo "preflight failed, not suspending"; chown -R kerem: $D/logs; exit 1; }
  snap BEFORE
  gw=$(ip -4 route show default | awk '{print $3; exit}')
  echo "TBX505X-S2IDLE-TEST start" > /dev/kmsg
  sync
  echo "### rtcwake -m freeze -s $secs  at $(date '+%T')"
  rtcwake -m freeze -s "$secs"; rc=$?
  echo "### rtcwake rc=$rc  back at $(date '+%T')"
  echo "TBX505X-S2IDLE-TEST resumed rc=$rc" > /dev/kmsg
  sleep 3
  snap AFTER
  echo "-- ping gateway $gw"; for i in 1 2 3 4 5 6 7 8 9 10; do ping -c1 -W2 "$gw" >/dev/null 2>&1 && { echo "  gateway reachable after ~${i}x"; break; }; sleep 2; done
  echo "-- dmesg from test start"
  dmesg | awk '/TBX505X-S2IDLE-TEST start/{p=1} p'
  echo "-- dmesg errors/warnings this boot (last 60)"
  dmesg -l err,warn | tail -60
  echo "### done"
  chown -R kerem: $D/logs
}

case $mode in
  check) pre; echo "(read-only; nothing changed)";;
  rtc)
    [ "$(id -u)" = 0 ] || { echo "needs root: sudo sh $0 rtc $secs"; exit 1; }
    pre || exit 1
    if [ "${TBX_DETACHED:-0}" != 1 ]; then
      systemd-run --unit=tbx505x-s2idle-test --collect --setenv=TBX_DETACHED=1 /bin/sh "$D/s2idle-test.sh" rtc "$secs" \
        && echo "Started. The tablet sleeps in ~1 s for ${secs} s, then wakes itself. Log in $D/logs/ (newest file)."
      exit $?
    fi
    run;;
  *) echo "usage: $0 [check | rtc SECONDS]"; exit 2;;
esac
