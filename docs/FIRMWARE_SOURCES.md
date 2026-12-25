# FIRMWARE_SOURCES: where redownloadable items come from
Exact mirror paths were not always recorded; listed sources are the ones used in the project threads.

| File | Source | Notes |
|---|---|---|
| TB-X505L_USR_S001149_2210181723_Q00015_ROW.zip | lolinet firmware mirror (mirrors.lolinet.com, Lenovo section), linked from the XDA guide below | Android 10 stock, ROW. Partitions inside are sparse; use desparse.py for vendor/system. |
| TB-X505L_S001028_200718_ROW.tar.xz | probably lolinet firmware mirror (from memory, not recorded) | 2020 stock firmware, recompressed from the unpacked folder. |
| X505L-stock-boot.img / X505L-stock-boot-patched.img | XDA guide "[GUIDE][ROM 16][X505X][GSI] LineageOS 23.0 ... on Lenovo Tab M10 HD TB-X505X" https://xdaforums.com/t/guide-rom-16-x505x-gsi-lineageos-23-0-android-16-qpr0-and-lower-on-lenovo-tab-m10-hd-tb-x505x-root-guide-w-fixes-for-all-faced-bugs.4777270/ | plain boot == ROM boot.img; patched = Magisk |
| r8 kernel boot image (tb-x505l-r8-c9-oc3645-cpu1305-boot.img) | https://github.com/starychenko/lenovo-tb-x505l-lowram-kernel (docs/INSTALL.md, docs/GPU_OVERCLOCK.md) | sha256 773611c6... published checksum matched |
| OC boot image (tb-x505l-r8-cpu2304-75hz-boot.img) | NOT downloadable: built locally by 20_android/cpu-oc-tooling/build-oc.py 2304 <mv> 75 from the r8 image | keep it (UNIQUE derivative, reproducible only with build-oc.py + r8) |
| lineage-17.1-20210808-UNOFFICIAL-treble_arm64_bvS.img.xz | probably AndyYan unofficial treble GSIs (SourceForge); source not recorded | arm64 bvS (vanilla+su) |
| lineage-20.0-20251021-UNOFFICIAL-arm64_bvN.img.gz | probably AndyYan LineageOS 20 GSI (SourceForge); source not recorded | worked with r8 |
| lineage-16.0 treble_arm_bvN / lineage-8-system-arm64-ab-vanilla-nosu | old unofficial GSIs | unusable on this device (32-bit / vendor mismatch) |
| platform-tools-latest-windows.zip | https://developer.android.com/tools/releases/platform-tools | |
| lk2nd-msm8952-23.1-r0.apk | postmarketOS package repo (lk2nd) / https://github.com/msm8916-mainline/lk2nd | currently flashed to recovery |
| stock-x505x-partitions | extracted from TB-X505X S001149 ROW firmware (same lolinet mirror) during battery-bringup-02 | |
| postmarketOS kernel/apks | postmarketOS edge repos; kernel source in 10_backups bundle | |
