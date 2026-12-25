#!/bin/sh
set -eu
PATH=/usr/sbin:/usr/bin:/sbin:/bin
export PATH
test "$(id -u)" = 0
case "$1" in
 lz4) old=zstd;;
 zstd) old=lz4;;
 *) exit 2;;
esac
dev=/dev/zram0
sys=/sys/block/zram0
test "$(uname -r)" = 7.1.3-msm89x7
test -b "$dev"
test "$(readlink -f "$dev")" = "$dev"
grep -Fq "[$old]" "$sys/comp_algorithm"
grep -qw "$1" "$sys/comp_algorithm"
size=$(cat "$sys/disksize")
test "$size" = 3007315968
test "$(cat /proc/sys/vm/page-cluster)" = 0
test "$(awk '/MemAvailable/ {print $2}' /proc/meminfo)" -ge 524288 || { echo 'Less than 512 MiB available. Leaving swap unchanged.'; exit 1; }
awk 'NR==2 && $1=="/dev/zram0" && $3==2936828 && $4==0 && $5==300 {ok=1} END{exit !(ok && NR==2)}' /proc/swaps || { echo 'Swap is in use or layout changed. Leaving it alone.'; exit 1; }
uuid=$(blkid -p -s UUID -o value "$dev")
test -n "$uuid"
setup(){
 for delay in 1 2 3; do
  if (echo 1 > "$sys/reset"); then break; fi
  sleep "$delay"
 done
 test "$(cat "$sys/disksize")" = 0 || return 1
 echo "$1" > "$sys/comp_algorithm" || return 1
 echo "$size" > "$sys/disksize" || return 1
 mkswap -q -U "$uuid" "$dev" || return 1
 swapon -p 300 "$dev" || return 1
}
restore(){
 trap - EXIT INT TERM HUP
 if ! grep -q '^/dev/zram0[[:space:]]' /proc/swaps; then
  echo "Restoring $old"
  if test -e "$sys/reset" && setup "$old"; then :
  else
   deviceinfo_zram_swap_algo="$old" /usr/bin/zramstart || { echo 'Swap recovery failed. Reboot to restore the boot settings.'; exit 1; }
  fi
 fi
 cat "$sys/comp_algorithm" /proc/swaps
}
trap restore EXIT
trap 'exit 1' INT TERM HUP
swapoff "$dev"
setup "$1"
grep -Fq "[$1]" "$sys/comp_algorithm"
grep -q '^/dev/zram0[[:space:]]' /proc/swaps
echo 'Runtime change complete. Boot settings untouched.'
