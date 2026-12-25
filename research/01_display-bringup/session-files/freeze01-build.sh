#!/bin/bash
set -euo pipefail
src=/home/user/tbx505x/session-2026-09-27/worktrees/display-clean-src
fresh=/home/user/tbx505x/session-2026-09-27/display-clean-build-01
out="$PWD/outputs/display-freeze-01/build"
base=/home/user/tbx505x/session-2026-09-27/abi-repair-01
test ! -e "$fresh"
test -s outputs/display-freeze-01/clean-source/STATIC_RECEIPT.json
test -z "$(git -C "$src" status --porcelain)"
mkdir -p "$fresh/build" "$fresh/objects/msm" "$fresh/objects/panel" "$fresh/objects/ubwc"
cp outputs/display-freeze-01/known-good/CONFIG "$fresh/build/.config"
export KBUILD_BUILD_USER=kerem KBUILD_BUILD_HOST=display-freeze
export KBUILD_BUILD_TIMESTAMP='Sun Oct 4 20:20:00 UTC 2026'
export SOURCE_DATE_EPOCH=1791145200
args=(-C "$src" O="$fresh/build" ARCH=arm64 LLVM=-22 PAHOLE="$base/tooling/dwarves-build/pahole" LOCALVERSION=)
make "${args[@]}" olddefconfig
test "$(sha256sum "$fresh/build/.config" | cut -d' ' -f1)" = 64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803
make "${args[@]}" modules_prepare
# Symbol inventory is an explicit frozen live-compatible build input, not an object/header reuse.
cp outputs/display-freeze-01/known-good/Module.symvers "$fresh/build/Module.symvers"
make "${args[@]}" -j4 qcom/sdm429-lenovo-tbx505x.dtb
make "${args[@]}" M="$src/drivers/gpu/drm/msm" MO="$fresh/objects/msm" -j4 modules
make "${args[@]}" M="$src/drivers/gpu/drm/panel/msm89x7-generated" MO="$fresh/objects/panel" -j4 panel-inx-ili9881c-800p.ko
make "${args[@]}" M="$src/drivers/soc/qcom" MO="$fresh/objects/ubwc" -j4 ubwc_config.ko
cp "$fresh/build/arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dtb" "$out/"
cp "$fresh/objects/msm/msm.ko" "$fresh/objects/panel/panel-inx-ili9881c-800p.ko" "$fresh/objects/ubwc/ubwc_config.ko" "$out/"
cp "$fresh/build/.config" "$out/CONFIG"
make "${args[@]}" -s kernelrelease
sha256sum "$out/"*.ko "$out/"*.dtb
printf 'CLEAN_MODULES_DTB_BUILD_PASS\n'
