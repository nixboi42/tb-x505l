# C2-only subtraction

Remove VCCA observation guard/log/getters; PLL lock log only; three host power PM/rate/enable logs and logging-only timestamps/rate getters; sparse host-enable snapshot, diagnostic19-register reads/counter/deferred logger consumption and prototype. Four files: dsi_host.c, dsi.h, phy/dsi_phy.c, phy/dsi_phy_12nm.c. Dormant header files left unchanged. Shared vco_hw and legacy error-clear bookkeeping retained.

Require exact subtract06 baseline, C2-only diff, unchanged functional register/PLL/PHY/PM/clock/regulator/panel/wait/error paths and strict whitespace/diff-check. Receipts/binary/ABI/package checks record gates. No tablet access before all gates PASS.
