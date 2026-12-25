#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/dsi-video-build-10
fresh=/home/user/tbx505x/session-2026-09-27/stock-phy-build-12
test ! -e "$fresh"
test "$(git -C "$old/source" diff --binary | sha256sum | cut -d' ' -f1)" = cd17e65860ef45baf9b5e5cf2592aae1a24bb6bf6bac6106cb75f60ea925f6e2
test "$(sha256sum "$old/source/drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c" | cut -d' ' -f1)" = dbf49b51c35fdf7e041744a1972f3a8ceae5f05edcab15b2e727c6045ec3b113
mkdir "$fresh"
cp -a "$old/source" "$fresh/source"
cp -a "$old/build" "$fresh/build"
cp "$old/source/drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c" outputs/stock-phy-build-12/source-files/dsi_phy_12nm.c
git -C "$old/source" diff --binary > outputs/stock-phy-build-12/accepted-baseline.patch
printf 'PROBE12_DISPOSABLE_COPY_READY\n'
