#!/bin/bash
set -euo pipefail
out="$PWD/outputs/display-freeze-01"
known="$out/known-good/changed-source"
stage="$out/clean-source"
src=/home/user/tbx505x/session-2026-09-27/worktrees/display-clean-src
test -z "$(git -C "$src" status --porcelain)"
commit() {
    git -C "$src" diff --check
    git -C "$src" -c user.name=DisplayFreeze -c user.email=display-freeze@localhost commit -F "$PWD/session-files/$1"
}
for f in arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts; do cp "$known/$f" "$src/$f"; git -C "$src" add "$f"; done
commit freeze01-message-1.txt
f=drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c
cp "$known/$f" "$src/$f"; git -C "$src" add "$f"; commit freeze01-message-2.txt
f=drivers/soc/qcom/ubwc_config.c
cp "$known/$f" "$src/$f"; git -C "$src" add "$f"; commit freeze01-message-3.txt
for f in drivers/gpu/drm/msm/Kconfig drivers/gpu/drm/msm/Makefile drivers/gpu/drm/msm/dsi/phy/dsi_phy.c drivers/gpu/drm/msm/dsi/phy/dsi_phy.h drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c; do
    cp "$stage/$f" "$src/$f"; git -C "$src" add "$f"
done
commit freeze01-message-4.txt
f=drivers/gpu/drm/msm/dsi/dsi_host.c
cp "$stage/$f" "$src/$f"; git -C "$src" add "$f"; commit freeze01-message-5.txt
printf 'FIRST_FIVE_LOGICAL_PATCHES_COMMITTED\n'
