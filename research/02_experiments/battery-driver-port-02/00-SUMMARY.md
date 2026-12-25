# TB-X505X battery framework Phase A

**PHASE_A_COMPILE_COMPLETE**

Common support compiles for **7.1.3-msm89x7**, AArch64, with Clang 22.1.8, W=1, KCFI and the accepted configuration plus exactly `CONFIG_QCOM_BATTERY_COMMON=m`. The final clean build compiled all four C objects, linked the module, passed modpost, and generated module BTF with zero compiler/build warnings. No SMB5/QG top-level driver was introduced or enabled.

Port: four C files (voter, battery-data, SDAM and PM), four namespaced public headers, two local Kbuild/Kconfig files and two parent integration edits. One Phase-A patch, checked forward against the accepted baseline index and backward against the edited tree. Exact files and SHA256 values are in PHASE_A_FILES.md and SOURCE_SHA256SUMS.

The actual module has **51 normal kernel imports**, all resolved by the preserved accepted vmlinux export table; **25 GPL exports** in `QCOM_BATTERY_COMMON`; **zero unresolved symbols**, including zero donor-private Qualcomm imports. The compiler opened 534 distinct headers. This establishes Phase-A closure only; it does not establish closure for the deferred SMB5/QG drivers.

Votables retain donor MIN/MAX/SET_ANY, replacement/disable behavior, callback-under-mutex, first/repeated-vote handling, equal-result effective-client retention and rerun semantics. Ten election/query/callback bodies match the related donor after namespacing and the documented invalid-type unlock correction. Host tests of the actual production C passed **21,306 assertions**, including concurrent votes, allocator failures, both exact stock profile tables, 56 kOhm ATL, 21 kOhm Sunwoda and no out-of-range fallback. ASan/UBSan reported no errors.

All 59 missing power-supply properties and all 204 frozen donor files are classified. Phase A adds **0 global enum values, 0 private enum values, 0 aliases and 0 power_supply core changes**: this library has no power-supply consumer or descriptor. Private get/set and userspace contracts are deliberately deferred until the actual driver consumers exist. The standard read-only INTERNAL_RESISTANCE equivalent is identified; the writable donor SOH ABI is not blindly mapped to read-only STATE_OF_HEALTH.

The profile parser represents all 16 LUTs per supplier, retaining raw 32-bit cells, temperature signs and all additional properties through an owned OF reference. SDAM uses bounded, byte-exact, peripheral-relative NVMEM transfers with a borrowed provider handle and no automatic initialization I/O. Native void alarms defer sleepable work while retaining a registered wake source; cancellation precedes synchronous work drain and wake-source release.

Worktree: `/home/user/tbx505x/worktrees/battery-phase-a-src`, branch `codex/battery-phase-a`. Accepted baseline: `01f7dc33ca2bf17ac10bcff47a21b64ee50a8d41`. Permanent source content/status are unchanged. Prior-phase manifests verified unchanged: 590 battery01, 555 battery02 and 4,659 design01 files. The tablet was never connected to or accessed during this phase; nothing was loaded or deployed.

This is compile and bounded logic evidence. Alarm wake-from-suspend, NVMEM provider bounds/ownership, hardware IRQs, charging policy and production QG SOC userspace consumption remain later validation. Compiling this library does not provide battery percentage or charging support.

| Identity | SHA256 |
| --- | --- |
| accepted_baseline_archive_sha256 | fa49998b85102268308c1502b6003e2ccd9e1a296e28bb47459b4cef5fc04f1b |
| source_manifest_sha256 | 18c4dac15328d89a6669e2b3793d2fcab16761a5f179782d384fd4c31e910f84 |
| patch_sha256 | 3a15c5d367a6410a15af3a26d944dd6efa6081d95bacb784461cd93aa70adad5 |
| module_sha256 | 433ac6bf074a2198d95c0a455b3c88fde04552aae057243f2e4a85ec9bd014ed |
| config_sha256 | 6b152c1a807e81cdf57248f3eaa180ec618021177dac47eb12297b945c7c2f36 |
| kernel_symvers_sha256 | d689498361153cb241ef03e56f858ab759a3c5a3f891721b02959f9ef84b8821 |
| compiler_sha256 | 0abbeac87be0485cf94f93e3ab6b5849fc664768c6e313384a4342a3a3b14681 |
| pahole_sha256 | 9d603da8b23021dc3c425444a5b9385347572c77d5b8ca1db45c8362f126b661 |


**One next action:** begin a separate compile-only SMB5/charger-master port against this common library, preserving inhibited hardware/DT binding.
