#!/bin/bash
set -euo pipefail
here=$(pwd)
v=$1
root=$HOME/perf713-series
base=$HOME/tbx505x/session-2026-09-27
p=$base/abi-repair-01/tooling/dwarves-build/pahole
src=$root/src
d=$root/build-$v
out=$root/$v
case "$v" in control|thin|thin-a53) ;; *) exit 1;; esac
mkdir -p "$out" "$d"
export PATH=/usr/lib/llvm-22/bin:/usr/sbin:/sbin:$PATH
export KBUILD_BUILD_USER=kerem KBUILD_BUILD_HOST=tbx505 KBUILD_BUILD_VERSION=1
export KBUILD_BUILD_TIMESTAMP='Fri Jul 24 22:00:03 UTC 2026'
test "$("$p" --version)" = v1.31
if [ ! -e "$root/source.ready" ]; then
 mkdir "$src"
 orig=$(readlink -f "$base/display-clean-build-01/build/source")
 tar -C "$orig" --exclude=.git -cf - . | tar -C "$src" -xf -
 tr -d '\r' < ../../idle/goodix.patch | patch -d "$src/drivers/input/touchscreen" -p1 --fuzz=0
 grep -q 'Goodix IRQ follows panel power' "$src/drivers/input/touchscreen/goodix.c"
 cp ../../idle/goodix.dtb "$root/board.dtb"
 tr -d '\r' < live.config > "$root/live"
 touch "$root/source.ready"
fi
flags=
if [ "$v" = thin-a53 ]; then flags=-mcpu=cortex-a53; fi
build(){ make -C "$src" O="$d" ARCH=arm64 LLVM=-22 PAHOLE="$p" LOCALVERSION="-perf-$v" KCFLAGS="$flags" -j3 "$@"; }
cp "$root/live" "$d/.config"
if [ "$v" != control ]; then
 "$src/scripts/config" --file "$d/.config" -d LTO_NONE -e LTO_CLANG_THIN
fi
build olddefconfig
cp "$d/.config" "$out/config"
"$src/scripts/diffconfig" "$root/live" "$out/config" | tee "$out/live.diff"
for f in DEBUG_INFO_BTF DEBUG_INFO_BTF_MODULES DRM_MSM_DSI_12NM_PHY; do grep -qx "CONFIG_$f=y" "$out/config"; done
for f in DRM_MSM DRM_PANEL_INX_ILI9881C_800P TOUCHSCREEN_GOODIX VIDEO_QCOM_VENUS; do grep -qx "CONFIG_$f=m" "$out/config"; done
if [ "$v" = control ]; then grep -qx CONFIG_LTO_NONE=y "$out/config"; else grep -qx CONFIG_LTO_CLANG_THIN=y "$out/config"; fi
if [ "$v" = thin-a53 ]; then cmp "$out/config" "$root/thin/config"; fi
build Image modules
rel=$(cat "$d/include/config/kernel.release")
test "$rel" = "7.1.3-msm89x7-perf-$v"
mkdir -p "$out/qg"
cp ../battery-telemetry-01/source/{Kbuild,*.c,*.h} "$out/qg/"
build M="$out/qg" modules
mkdir -p "$out/nfq"
cp "$src"/net/netfilter/{nfnetlink_queue.c,nft_queue.c} "$out/nfq/"
printf 'obj-m += nfnetlink_queue.o nft_queue.o\nccflags-y += -I%s/net/netfilter\n' "$src" > "$out/nfq/Kbuild"
build M="$out/nfq" modules
build INSTALL_MOD_PATH="$out/stage" INSTALL_MOD_STRIP=1 DEPMOD=true modules_install
build M="$out/qg" INSTALL_MOD_PATH="$out/stage" INSTALL_MOD_STRIP=1 DEPMOD=true modules_install
build M="$out/nfq" INSTALL_MOD_PATH="$out/stage" INSTALL_MOD_STRIP=1 DEPMOD=true modules_install
cp "$d"/{System.map,Module.symvers,arch/arm64/boot/Image} "$out/"
cp "$d/kernel/sched/.core.o.cmd" "$out/core.cmd"
cp "$root/board.dtb" "$out/sdm429-lenovo-tbx505x.dtb"
echo "$rel" > "$out/release"
touch "$out/built"
