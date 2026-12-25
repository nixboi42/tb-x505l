#!/bin/bash
set -euo pipefail
old=/home/user/tbx505x/session-2026-09-27/instrumentation-build-04
fresh=/home/user/tbx505x/session-2026-09-27/clock-fix-build-05
out=outputs/clock-fix-build-05
test ! -e "$fresh"
test ! -e "$out"
test "$(git -C "$old/source" diff --binary | sha256sum | cut -d' ' -f1)" = 2fdb7f54b4c338cca0afd73fc58237e95b80e9ec4ed1257f6541287bcb1289c2
test "$(sha256sum "$old/build/.config" | cut -d' ' -f1)" = 64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803
mkdir "$fresh" "$out" "$out/source-files"
git clone --shared --no-hardlinks "$old/source" "$fresh/source" > "$out/source-clone.log" 2>&1
git -C "$old/source" diff --binary > "$out/probe04-baseline.patch"
git -C "$fresh/source" apply "$PWD/$out/probe04-baseline.patch"
cp "$old/source/drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c" "$fresh/source/drivers/gpu/drm/msm/dsi/phy/"
cp "$old/source/drivers/gpu/drm/msm/dsi/tbx_probe04_trace.h" "$fresh/source/drivers/gpu/drm/msm/dsi/"
cp -a "$old/build" "$fresh/build"
cp "$old/source/drivers/gpu/drm/msm/dsi/dsi_host.c" "$out/source-files/"
git -C "$fresh/source" status --short > "$out/source-status-before.txt"
sha256sum "$old/objects-probe04-v2/msm.ko" "$old/build/.config" > "$out/input-identities.sha256"
grep -n 'compatible =' "$fresh/source/arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts" | head -8
printf 'PROBE05_DISPOSABLE_READY\n'
