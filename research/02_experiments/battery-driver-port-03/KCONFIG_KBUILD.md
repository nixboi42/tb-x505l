# Kconfig / Kbuild status

No production SMB5 option or Kbuild integration was added because the mandatory safety-stop condition was confirmed before production edits. The new worktree remains exactly the completed Phase-A baseline. CONFIG_QCOM_BATTERY_COMMON=m is unchanged. No running kernel/tablet config was modified.

The preserved final.config is byte-identical to Phase-A baseline.config (SHA2566b152c1a807e81cdf57248f3eaa180ec618021177dac47eb12297b945c7c2f36). Native baseline rebuild uses Clang/LLD 22.1.8, ARCH=arm64, W=1, LOCALVERSION= and pahole 1.31; modpost/BTF passed. Target release7.1.3-msm89x7.

staging/Makefile is an external diagnostic composite listing only the six required donor objects. It is not sourced by kernel Kbuild, not committed to the worktree and not a deployable module. tests/thermal-api/Makefile builds only the diagnostic object against current headers and intentionally fails on removed events.

After resolving safety semantics, introduce CONFIG_CHARGER_QCOM_SMB5 as a separate tristate depending on QCOM_BATTERY_COMMON and required native providers (power_supply, IIO, extcon, regmap/SPMI, regulator, OF, alarmtimer as used). Keep voter/profile/PM support in the common module with namespace imports. Do not add an enabled DT node or install/load a module. The full driver must have a reviewed bind barrier for this compile-only stage; unbound DT alone must not be described as a read-only probe implementation.
