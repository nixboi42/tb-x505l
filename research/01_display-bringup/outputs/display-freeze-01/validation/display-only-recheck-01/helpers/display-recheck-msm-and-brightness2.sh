#!/bin/sh
set -eu
ROOT=/root/tbx505x-display-clean-01
RUN_ID=display-only-recheck-01-boot2
export RUN_ID
sh "$ROOT/tools/msm-once.sh"
for startup_poll in 1 2 3 4 5; do
    if [ -c /dev/dri/card1 ] && grep -q msmdrmfb /proc/fb; then break; fi
    sleep 1
done
[ -c /dev/dri/card1 ]
grep -q msmdrmfb /proc/fb
[ "$(sha256sum /home/user/display-recheck-brightness.py | cut -d ' ' -f1)" = 215f30d7143240c0d354c5fa54d151fe60c963486a4729c7d6d7ae479e741934 ]
printf 'PRE_BRIGHTNESS_CLOCKS\n'
grep -E '(^[[:space:]]*clock|dsi0vco|pclk0_clk_src|byte0_clk_src|gcc_mdss_pclk0|gcc_mdss_byte0)' /sys/kernel/debug/clk/clk_summary || :
printf 'PRE_BLANK_BRIGHTNESS_BEGIN\n'
python3 /home/user/display-recheck-brightness.py "$RUN_ID" pre-blank
printf 'PRE_BLANK_BRIGHTNESS_SETTER_PAIR_PASS\n'
