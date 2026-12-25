#!/bin/bash
set -euo pipefail
base=/home/user/tbx505x/session-2026-09-27/abi-repair-01
fresh=/home/user/tbx505x/session-2026-09-27/instrumentation-build-04
out=outputs/instrumentation-build-04
obj="$fresh/objects-probe04-v2"
test ! -e "$obj"
cp "$base/evidence/live-config" "$fresh/build/.config"
sha256sum "$fresh/build/.config" > "$out/config-before-normalize.sha256"
"$fresh/source/scripts/config" --file "$fresh/build/.config" -e DRM_MSM_DSI_12NM_PHY
make -C "$fresh/source" O="$fresh/build" ARCH=arm64 LLVM=-22 \
  PAHOLE="$base/tooling/dwarves-build/pahole" LOCALVERSION= olddefconfig
sha256sum "$fresh/build/.config" > "$out/config-after-normalize.sha256"
test "$(sha256sum "$fresh/build/.config" | cut -d' ' -f1)" = 64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803
make -C "$fresh/source" O="$fresh/build" ARCH=arm64 LLVM=-22 \
  PAHOLE="$base/tooling/dwarves-build/pahole" LOCALVERSION= modules_prepare
mkdir "$obj"
make -C "$fresh/source" O="$fresh/build" ARCH=arm64 LLVM=-22 \
  PAHOLE="$base/tooling/dwarves-build/pahole" \
  LOCALVERSION= M="$fresh/source/drivers/gpu/drm/msm" MO="$obj" modules
sha256sum "$obj/msm.ko" > "$out/probe04-msm.sha256"
printf 'PROBE04_BUILD_PASS=%s\n' "$obj/msm.ko"
