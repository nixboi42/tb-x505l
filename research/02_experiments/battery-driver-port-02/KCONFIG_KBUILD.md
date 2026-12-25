# Phase-A-only build

One new symbol: CONFIG_QCOM_BATTERY_COMMON (tristate), inside POWER_SUPPLY, depending on OF, NVMEM, RTC_CLASS and PM_SLEEP. This phase builds it as m. Defaults do not enable it automatically. It does not select SMB5, QG, a DT consumer, parallel charger, USB role policy or a board-specific option.

Parent drivers/power/supply/Makefile adds qcom-battery-common/. Parent Kconfig sources the new local Kconfig. Local Makefile combines exactly voter.o, battery-data.o, sdam.o and pm.o into qcom-battery-common.ko. No build of qpnp-smb5.c or qpnp-qg.c is possible through this symbol.

build/config.diff proves the final accepted.config to phase-a.config change is exactly one added CONFIG_QCOM_BATTERY_COMMON=m line. Existing generic power, PM, RTC, NVMEM, debugfs and accepted display settings are unchanged. CONFIG_CFI is retained; no warning mask/type coercion or donor-only module dependency is introduced.

Actual command (existing tools, Linux build host):

```
PATH=/usr/lib/llvm-22/bin:$PATH make -C /home/user/tbx505x/worktrees/battery-phase-a-src  O=/home/user/tbx505x/worktrees/battery-phase-a-build ARCH=arm64 LLVM=1 LOCALVERSION=  PAHOLE=/home/user/tbx505x/session-2026-09-27/abi-repair-01/tooling/dwarves-build/pahole  W=1 -j4 M=/home/user/tbx505x/worktrees/battery-phase-a-src/drivers/power/supply/qcom-battery-common modules
```

olddefconfig/modules_prepare run in the separate build directory. Modpost consumes the preserved 15,052-entry accepted full kernel Module.symvers (not the empty module-only table). BTF base comes from the preserved full kernel's real DWARF converted on an isolated copy with target Makefile.btf/pahole 1.31 flags. No full kernel, DTB or tablet image was rebuilt/deployed. Exact command/flags/header dependencies, config, compiled module and BTF receipt are preserved under build/ and raw/.
