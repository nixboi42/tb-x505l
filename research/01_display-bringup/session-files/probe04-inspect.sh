#!/bin/bash
set -euo pipefail
base=/home/user/tbx505x/session-2026-09-27/abi-repair-01
fresh=/home/user/tbx505x/session-2026-09-27/instrumentation-build-04
out=outputs/instrumentation-build-04
for t in kretprobe kretprobe_instance kprobe rethook_node rethook; do
  "$base/tooling/dwarves-build/pahole" -F btf -C "$t" "$base/evidence/live-btf-vmlinux" > "$out/live-btf-$t.txt" 2> "$out/live-btf-$t.warnings"
  printf 'TYPE=%s\n' "$t"
  cat "$out/live-btf-$t.txt"
done
grep -nE 'get_kretprobe|enable_kprobe|disable_kprobe' "$fresh/source/kernel/kprobes.c"
grep -E 'CONFIG_(KPROBE|KRETPROBE|RETHOOK|MODVERSIONS|DEBUG_INFO_BTF|DRM_MSM_DSI_12NM)' "$fresh/build/.config"
