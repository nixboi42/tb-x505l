#!/bin/sh
set -eu
. /root/tbx505x-display-clean-01/tools/common.sh
guard_base
sh "$ROOT/tools/baseline.sh"
python3 "$ROOT/tools/package.py"
python3 "$ROOT/tools/abi.py"
[ "$(modinfo -F depends "$PKG/payload/modules/msm.ko")" = 'drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper' ]
for dep in drm_exec drm_gpuvm gpu-sched mdt_loader drm_display_helper; do [ -f "$(modinfo -n "$dep")" ]; done
printf 'CLEAN_SEMANTIC_PREFLIGHT_PASS\n'
