#!/bin/bash
set -euo pipefail
fresh=/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-06
python3 session-files/subtract06-audit.py before V2
cp outputs/display-freeze-01/cleanup-regression-06/source-files/dsi_phy.h "$fresh/source/drivers/gpu/drm/msm/dsi/phy/dsi_phy.h"
cp outputs/display-freeze-01/cleanup-regression-06/source-files/dsi_phy_12nm.c "$fresh/source/drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c"
python3 session-files/subtract06-audit.py after V2
printf 'C1_CORRECTED_SOURCE_GATE_PASS\n'
