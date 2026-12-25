#!/bin/sh
set -eu
cd /home/user/perf713.eGI7xn
test "$(id -u)" = 0
test "$(uname -r)" = 7.1.3-msm89x7
test "$(cat /proc/sys/vm/page-cluster)" = 0
test "$(awk '/MemAvailable/ {print $2}' /proc/meminfo)" -gt 300000
run() { setpriv --reuid=10000 --regid=10000 --clear-groups --no-new-privs ./bench "$@"; }
ctl=/sys/class/zram-control
sched=/sys/block/mmcblk0/queue/scheduler
num=
restore=
release_test(){
 test "$num" -gt 0 || return 1
 if grep -q "^/dev/zram$num " /proc/swaps; then return 1; fi
 for delay in 1 1 2 3 5; do
  sleep "$delay"
  if (echo "$num" > "$ctl/hot_remove") 2>/dev/null; then num=; return 0; fi
 done
 echo "Could not remove test zram$num" >&2
 return 1
}
cleanup(){
 if [ -n "$restore" ]; then echo mq-deadline > "$sched"; cat "$sched"; fi
 if [ -n "$num" ]; then release_test; fi
}
trap cleanup EXIT
trap 'exit 1' INT TERM HUP
case "${1:-}" in
zram)
 if test -e /sys/block/zram1; then
  grep -q '^ *33554432 18630617 19120128 ' /sys/block/zram1/mm_stat
  grep -Fq '[lz4]' /sys/block/zram1/comp_algorithm
  test "$(cat /sys/block/zram1/disksize)" = 33554432
  num=1
  release_test
 fi
 for algo in zstd lz4 lz4 zstd zstd lz4; do
  n=$(cat "$ctl/hot_add")
  test "$n" -gt 0
  num=$n
  dev=/dev/zram$n
  sys=/sys/block/zram$n
  sleep 1
  test -b "$dev"
  test "$(cat "$sys/disksize")" = 0
  echo "$algo" > "$sys/comp_algorithm"
  echo 33554432 > "$sys/disksize"
  cat "$sys/comp_algorithm"
  run zram 3<>"$dev"
  cat "$sys/mm_stat"
  release_test
 done
 cat /proc/swaps
 ;;
io)
 test "$(cat /sys/block/loop0/loop/backing_file)" = /dev/mmcblk0p58
 grep -Fq '[mq-deadline]' "$sched"
 grep -qw bfq "$sched"
 restore=yes
 for s in mq-deadline bfq bfq mq-deadline mq-deadline bfq; do
  echo "$s" > "$sched"
  sleep 2
  cat "$sched"
  run io
 done
 ;;
*) exit 2;;
esac
