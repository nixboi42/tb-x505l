#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-03
fresh=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-04
test ! -e "$fresh"
python3 session-files/subtract04-audit.py before
mkdir "$fresh"
cp -a "$old/source" "$fresh/source"
cp -a "$old/build" "$fresh/build"
cp outputs/display-freeze-01/cleanup-regression-04/source-files/dsi_host.c "$fresh/source/drivers/gpu/drm/msm/dsi/dsi_host.c"
python3 session-files/subtract04-audit.py after
printf 'B1_SOURCE_GATE_PASS\n'
