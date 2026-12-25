#!/bin/bash
set -euo pipefail
out=outputs/display-freeze-01
test -s "$out/known-good/FREEZE_RECEIPT.json"
parent=/home/user/tbx505x/session-2026-09-27/stock-phy-build-12/source
clean=/home/user/tbx505x/session-2026-09-27/worktrees/display-clean-src
test ! -e "$clean"
git -C "$parent" worktree add --detach "$clean" 57ea9b913b941efb86215f9997e13c8ad7172986
mkdir "$out/clean-source" "$out/patches" "$out/build" "$out/package" "$out/validation"
for f in drivers/gpu/drm/msm/Kconfig drivers/gpu/drm/msm/Makefile drivers/gpu/drm/msm/dsi/dsi_host.c drivers/gpu/drm/msm/dsi/phy/dsi_phy.c drivers/gpu/drm/msm/dsi/phy/dsi_phy.h; do
    mkdir -p "$out/clean-source/$(dirname "$f")"
    cp "$clean/$f" "$out/clean-source/$f"
done
cp "$parent/drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c" "$out/clean-source/drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c"
git -C "$clean" status --porcelain
printf 'NEW_CLEAN_WORKTREE_READY; KNOWN_GOOD_UNCHANGED\n'
