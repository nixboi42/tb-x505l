#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-04
fresh=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-05
test ! -e "$fresh"
python3 session-files/subtract05-audit.py before
mkdir "$fresh"
cp -a "$old/source" "$fresh/source"
cp -a "$old/build" "$fresh/build"
cp outputs/display-freeze-01/cleanup-regression-05/source-files/tbx_probe04_trace.h "$fresh/source/drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h"
python3 session-files/subtract05-audit.py after
printf 'B2_PROBE_SOURCE_GATE_PASS\n'
