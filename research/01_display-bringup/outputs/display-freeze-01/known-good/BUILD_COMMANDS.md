# Exact working build commands

```sh
#!/bin/bash
set -euo pipefail
fresh=/home/user/tbx505x/session-2026-09-27/stock-phy-build-12
base=/home/user/tbx505x/session-2026-09-27/abi-repair-01
out=outputs/stock-phy-build-12
cp "$out/source-files/dsi_phy_12nm.c" "$fresh/source/drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c"
python3 session-files/probe12-audit.py
test "$(sha256sum "$fresh/build/.config" | cut -d' ' -f1)" = 64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803
make -C "$fresh/source" O="$fresh/build" ARCH=arm64 LLVM=-22 PAHOLE="$base/tooling/dwarves-build/pahole" LOCALVERSION= modules_prepare
mkdir "$fresh/objects-probe12"
make -C "$fresh/source" O="$fresh/build" ARCH=arm64 LLVM=-22 PAHOLE="$base/tooling/dwarves-build/pahole" LOCALVERSION= M="$fresh/source/drivers/gpu/drm/msm" MO="$fresh/objects-probe12" -j4 modules
sha256sum "$fresh/objects-probe12/msm.ko"
printf 'PROBE12_MODULE_BUILD_PASS\n'
```
