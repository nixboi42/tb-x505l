#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/stock-phy-build-12
fresh=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-02
test ! -e "$fresh"
python3 session-files/subtract02-audit.py before
test "$(sha256sum "$old/objects-probe12/msm.ko" | cut -d' ' -f1)" = fcd2837c7a01ccfbb4b1f246b486ea1ed05652b48dc13726cfedb9fc46da18ba
mkdir "$fresh"
cp -a "$old/source" "$fresh/source"
cp -a "$old/build" "$fresh/build"
# Only the locally apply_patch-authored experimental source file is replaced.
cp outputs/display-freeze-01/cleanup-regression-02/source-files/dsi_phy_12nm.c "$fresh/source/drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c"
python3 session-files/subtract02-audit.py after
printf 'POST_PHY_SUBTRACTION_SOURCE_STATIC_PASS\n'
