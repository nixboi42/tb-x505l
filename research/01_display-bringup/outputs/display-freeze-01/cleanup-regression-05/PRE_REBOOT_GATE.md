# All pre-hardware gates: PASS

Source/static gate: exact working source verified; only provider-probe subtraction in one header. Strict whitespace and diff-check passed. Binary gate confirms no provider-probe imports/callbacks/objects/logging remain and original snapshot/power/PHY observations remain. Build uses Clang22.1.8/pahole1.31, unchanged live-compatible config, separate module-only output, no stripping.

MSM SHA25680c8db455ddb8f2f94ad6d5c90076835a59d73e50baf5c35b2daeae11276bb81. Package SHA256410f15ac6029e535cbda990a0401084291e0405c35a59bd3e3d3df6bec1809d7. AArch64/release7.1.3-msm89x7, this_module0x500, expected vermagic/KCFI init0x6fbb3035 and241 type IDs, MODVERSIONS disabled. Deployment BTF absent as in successful baseline; BTF_MODULES config retained. Source RELATED_SOURCE.

Known-good UBWC/panel/DTB preserved byte-identically. Complete package paths/count/0644 modes/hash gates passed, no Image/boot.img. Tool scripts LF verified, tools archive326e954355e34eb16b35f8c16c352258711c82a52af4e6595cafbce6922b330b.

Working boot <UUID> passively captured completely before reboot. Capture initially still in flight at early host checks; no reboot occurred until process completed rc0 and end marker validated. Full journal/dmesg, module/DRM/clock/regulator/cached brightness state preserved in working-boot-preserved.txt SHA256f174b4a456c7b400c4af4ae7c2bde7e31f59fc93da2728247f7eb2b1a6081a9d. All existing state copied in working-state.tar.gz SHA2562114bca0c186e13034b962a85da7452fde926541ab993d89b462c4543efa5a2a; expected boot and previous MSM rc0 verified. No useful existing boot logs left tablet-only.

Exactly one guarded reboot issued after preservation. No unloaded modules, boot/kernel/initramfs/DT/module-tree edit, actual_brightness query or brightness/clock experiment.
