#!/bin/sh
set -eu
ROOT=/root/tbx505x-display-clean-01
RUN_ID=display-only-recheck-01-boot1
STATE=$ROOT/state/$RUN_ID
export RUN_ID
[ "$(cat /proc/sys/kernel/random/boot_id)" = "$(cat "$STATE/expected-boot-id")" ]
[ ! -e "$STATE/brightness-stop.flag" ]
[ ! -e "$STATE/blank-unblank-attempted.flag" ]
python3 -c 'import json; assert json.load(open("/root/tbx505x-display-clean-01/state/display-only-recheck-01-boot1/pre-blank-brightness-result.json"))["pass"]'
[ "$(sha256sum /home/user/display-recheck-brightness.py | cut -d ' ' -f1)" = 215f30d7143240c0d354c5fa54d151fe60c963486a4729c7d6d7ae479e741934 ]
set -C; date -Iseconds > "$STATE/blank-unblank-attempted.flag"; set +C
printf 'BLANK_START '; date -Iseconds; cat /proc/uptime
printf '1\n' > /sys/class/graphics/fb0/blank
printf 'BLANK_WRITE_RC=0\n'
sleep 2
printf 'UNBLANK_START '; date -Iseconds; cat /proc/uptime
printf '0\n' > /sys/class/graphics/fb0/blank
printf 'UNBLANK_WRITE_RC=0\n'
sleep 3
printf 'POST_UNBLANK_BRIGHTNESS_BEGIN\n'
python3 /home/user/display-recheck-brightness.py "$RUN_ID" post-unblank
printf 'BLANK_UNBLANK_POST_BRIGHTNESS_SETTER_PASS\n'
