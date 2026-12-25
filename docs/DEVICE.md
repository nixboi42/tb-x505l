# Device notes

Condensed from the private project archive. Paths that start with a number, such as `20_android`, refer to
that archive, not to this repository. Dates are 2026.

## 1. Device identity and hardware
- Lenovo Tab M10 HD (1st gen). Model: TB-X505L (LTE). Early notes call it TB-X505X; corrected on 2026-12-15. X505L and X505X power DT/config are byte-identical (see 30_linux-port/02_experiments-2026-10_to_12/battery-bringup-02).
- SoC Qualcomm SDM429 (msm8937 family, 4x Cortex-A53). Stock max CPU 2016 MHz.
- GPU: reports Adreno 505 (chipid 0x05000500 comes from DT compatible, not silicon). Stock Lenovo DT says chipid 0x5000400 = Adreno 504, speed bins 650/560/510/320 MHz selected by qfprom fuses 0xa6004 (mask 0xc00000>>22) | 0xa6008 (mask 0x600>>7). Real measured GPU ceiling on this unit: 364.5 MHz (GPLL3 path). 450 MHz requests silently run ~364 MHz (measured). Expect A504-vs-A505 quirks under Mesa/freedreno.
- PMICs: PM8953 (USID 0/1) + PMI632 (USID 2/3). Charger PMI632 SMB5 (qcom,qpnp-smb5), fuel gauge PMI632 QG @0x4800, SDAM @0xb100. Battery profiles: ATL 4850 mAh 56 kOhm, LWN Sunwoda.
- Panel: INX ILI9881C 800x1280, 4-lane DSI RGB888 burst video, 209 init commands. Stock PHY data-lane timing bytes 1b 0b 0c 07 05 09 07 0b.
- Touch: Goodix (I2C). Wi-Fi/BT: WCN3660B. Modem present (IMEI intact; never tested with SIM).
- Partitioning: A-only, system-as-root. Vendor = Android 10 (Q00015). phh-style "b" arm64 GSIs boot. dtbo partition exists (stock X505L dtbo required).
- Stock firmware: TB-X505L_USR_S001149_2210181723_Q00015_ROW (Android 10, kernel 4.9.205-perf+).

## 2. Android state (current)
| Item | Value |
|---|---|
| System | LineageOS 17.1 20210808 UNOFFICIAL treble_arm64_bvS (Android 10) GSI. Source archive: 40_firmware-redownloadable/gsi/lineage-17.1-...img.xz |
| Boot (installed) | 20_android/boot-images/tb-x505l-r8-cpu2304-75hz-boot.img sha256 5610ce7b82d47e1eb155ba1a1a6ca1594b21a390b9c20b854834c72c7063d08d |
| Boot rollback | 20_android/boot-images/tb-x505l-r8-c9-oc3645-cpu1305-boot.img sha256 773611c66e7458529446c05aa974c25d4c4cef8a7d49329af40bd3ea1f75b4ce (r8 original: CPU 2016 max, min 1305, GPU 364.5, 60 Hz) |
| Stock boot | X505L-stock-boot.img sha256 3ec41d9927659b64c34ebbc06001c9ec2c16a5702a8f31e5491a3ae439a3b972 (== boot.img inside stock ROM zip) |
| Magisk-patched stock boot | X505L-stock-boot-patched.img sha256 984e5d0acbb1a2c51f0ab3fdd057d36fad0fc9099915ab10ea3d6f839bbc9561 (from XDA guide) |
| vbmeta | vbmeta.img (4096 B) sha256 f6da5489fd877cb69cf61fa721cfd6d77e530084aefe9b96664f818947ff61f6, flashed with --disable-verity --disable-verification |
| dtbo, vendor | stock X505L from ROM zip (restoring them fixed bootloops) |
| recovery | lk2nd 23.1 (msm8952 build) - Linux bootloader; stock recovery.img is in the ROM zip |
| Nav bar | forced on via setting (GSI default hid it) |

r8 kernel = starychenko "lenovo-tb-x505l-lowram-kernel" (GitHub). Overclock built by 20_android/cpu-oc-tooling/build-oc.py:
- Usage: build-oc.py MHZ MV_ADD FPS OUT.img [gpuprobe]. MHZ multiple of 19.2, 2035-2400. Patches decompressed Image: PLL table entry @0x1C1A148 (2016 MHz,L=105 -> new), PLL fmax @0x1C1A178, panel FPS default @0x57F250/0x57F264 (instruction patch), and the 2nd appended DTB (SDM429 MTP): cpu speed4-bin-v0-c1 2016000000->new, cpufreq-table, cpubw map. MV_ADD raises corner-6 voltage/CPR. Source image: ../boot-images/ or OC_SRC, checked by sha256.
- Installed config: 2304 MHz, ~960 mV of 980 mV vendor limit for corner 6; 75 Hz. 4-min all-core load: no errors, 67 C.
- Quirks: 75 Hz activates only after one screen off/on after boot. Wi-Fi may take up to 2 min after boot (wake screen helps). If random reboots/freezes: rebuild at 2208 MHz (tested OK at 2208/70 Hz). Cromite crashes = app bug (reproduced at stock clocks). GPU >364.5 MHz impossible.
- Live-test method used: fastboot boot <img> (RAM boot, nothing written) -> test -> fastboot flash boot <img> -> verify readback hash.

Android history: LineageOS 20 (A13, bvN) + r8 worked (2026-12-15). LineageOS 15.1 ("lineage-8-system-arm64-ab-vanilla-nosu") bootloops: vendor too new (A10 sepolicy/libs). LineageOS 16.0 file is 32-bit arm (treble_arm_bvN) -> unusable. Every GSI switch: fastboot erase system; flash system <gsi>; flash vbmeta --disable-verity --disable-verification; flash boot; fastboot -w. If bootloop: flash stock X505L dtbo + vendor from ROM zip, then wipe.

## 3. Linux port (postmarketOS) - ended 2026-12-15, reference only
- Distro: postmarketOS edge, device sdm429-lenovo-tbx505x, kernel 7.1.3-msm89x7 (apk linux-postmarketos-qcom-msm89x7 7.1.3-r0, should be pinned). Built in WSL Debian /home/user/tbx505x/ with Clang 22.1.8. Kernel git: 10_backups/wsl-kernel-source-2026-12-06/msm89x7-linux-all-branches.bundle (git clone from bundle) + per-worktree diffs/configs in trees/.
- Known-good full kernel source tarball: 30_linux-port/01_display-bringup-2026-09/outputs/display-freeze-01/known-good/PROBE12_FULL_SOURCE.tar.gz (561 MB).
- Display bring-up root cause (Sept-Oct): (1) module ABI: pahole 1.20 dropped CONFIG_DEBUG_INFO_BTF(_MODULES) -> struct module 0x4c0 vs 0x500; fixed. (2) DSI pclk RCG -EBUSY from OPP drop between command packets; fixed by retaining OPP vote (Probe-05). (3) FIFO overflow / no image: stock PHY data-lane timing bytes mis-transcribed (50/90/70 instead of 05/09/07); fixed in Probe-12 -> working LCD. Reviewed display DTB sha256 4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d.
- Permanent display install 2026-10 (display-permanent-01), 3 boots verified. Sxmo install (2026-10-06) replaced the DTB with stock (MDSS disabled) -> fixed 2026-12-06 with tbx505x-display-dtb-guard.{service,path} (restores DTB by hash).
- DTB lineage on device: 4eeb4cce (display) -> 4e77ed68924908f157c5d17725f8abfb3803e48d3f296b0c20453b91533e38e5 (+venus_mem okay, HW decode via V4L2; Firefox can't use it) -> 088cb322... (+volume-key wake for s2idle). File: 20_android/fastboot-rescue-tools/live-088cb322.dtb.
- GPU: freedreno works (A5xx); the initramfs a530_pm4.fw -2 load error is harmless. Fuse read blocked (CONFIG_NVMEM_SYSFS off).
- Battery: power_supply absent in mainline DT. SMB5 charger port BLOCKED on safety (missing FB blank thermal events, ownership gaps; battery-driver-port-03/04/05; do NOT resume without board schematic). PMI632 charges autonomously on HW defaults (float 4.35 V, 1.0 A). Read-only QG module tbx505x_qg_ro v4 (coulomb counting from I_ACCUM 0x488B..D / ACCUM_CNT 0x488E, plus pmi632-usb supply, no regmap writes) installed at boot; hash a7ce0a7d...; source/ko in 10_backups/tablet-linux-home-final-2026-12-15/battery-telemetry-02; rebuild after kernel update.
- Suspend: s2idle RTC test passed; volume-key wake DTB 088cb322.
- Touch: Goodix v2 module with DRM panel-follower (idle/GOODIX.md). Initramfs (fast) sha256 98b44cf90753ea7b840034dd8f35a4f59ef57712014a32242f15de8d535afd2d.
- zram: tuned profile keeps swappiness 180; LZ4 vs Zstd measured (perf-713).
- apk lesson: never partial-upgrade (linux-pam 1.7.3 broke login; fixed via /etc/pam.d/systemd-user without pam_selinux). systemd 263 upgrade moved udevadm -> emergency mode; fixed with apk fix. Use apk add --no-upgrade.
- Recovery technique: lk2nd fastboot `fastboot boot` RAM-boot of rescue image with telnet (20_android/fastboot-rescue-tools/rescue*.img, make-rescue*.sh, mkqcboot.py, tn.py). USB NCM networking needs the Windows CDC NCM driver bound.
