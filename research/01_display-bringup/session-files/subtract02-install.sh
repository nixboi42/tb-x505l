#!/bin/sh
set -eu
ROOT=/root/tbx505x-post-phy-subtract-02
[ -s "$ROOT/state/reboot-authorized-once.flag" ]
[ ! -e "$ROOT/package" ]; [ ! -e "$ROOT/tools" ]
! grep -Eq '^(msm|ubwc_config|panel_inx_ili9881c_800p)[[:space:]]' /proc/modules
[ "$(sha256sum /home/user/post-phy-subtract-02.tar.gz | cut -d' ' -f1)" = 6bd2f514857df9c11d1808f833afba8376085a82223d4fce47efdb30609ca928 ]
tar -xzf /home/user/post-phy-subtract-02.tar.gz -C "$ROOT"
[ "$(sha256sum /home/user/post-phy-subtract-02-tools.tar.gz | cut -d' ' -f1)" = 49cb92f48b9d30919532c71a0eaf447de35419fbdfd25d0395451bd4137d3b37 ]
tar -xzf /home/user/post-phy-subtract-02-tools.tar.gz -C "$ROOT"
sh "$ROOT/tools/baseline.sh"
