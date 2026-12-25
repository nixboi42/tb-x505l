#!/bin/sh
set -eu
[ "$(id -u)" = 0 ]
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
sync
reboot
