#!/bin/bash
set -eu
src=$(readlink -f "$HOME/tbx505x/session-2026-09-27/display-clean-build-01/build/source")
test -f "$src/Makefile"
out=$(mktemp -d "$HOME/perf713.XXXXXX")
echo "$out"
for v in control thin thin-a53; do
 d=$out/$v
 mkdir "$d"
 tr -d '\r' < live.config > "$d/.config"
 flags=
 if [ "$v" != control ]; then
  "$src/scripts/config" --file "$d/.config" -d LTO_NONE -e LTO_CLANG_THIN
 fi
 if [ "$v" = thin-a53 ]; then flags=-mcpu=cortex-a53; fi
 build(){ make -s -C "$src" O="$d" ARCH=arm64 LLVM=-22 KCFLAGS="$flags" -j3 "$@"; }
 build olddefconfig
 grep -E '^CONFIG_LTO_' "$d/.config"
 if [ "$v" != control ]; then grep -qx CONFIG_LTO_CLANG_THIN=y "$d/.config"; fi
 build kernel/sched/core.o
 file "$d/kernel/sched/core.o"
 if [ -n "$flags" ]; then grep -q -- "$flags" "$d/kernel/sched/.core.o.cmd"; fi
done
"$src/scripts/diffconfig" "$out/control/.config" "$out/thin/.config"
cmp "$out/thin/.config" "$out/thin-a53/.config"
