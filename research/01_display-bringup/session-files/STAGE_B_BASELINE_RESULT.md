# TB-X505X Stage B Baseline Result

## Verdict

**STAGE_B_BASELINE_PASS**

The reviewed DTB booted with the kmod-only blacklist, stock display modules remained absent, and simpledrm/card0 remained operational. No native Stage B module insertion was attempted.

## Verified boot

- Boot ID: `<UUID>`.
- Kernel/architecture: `7.1.3-msm89x7`, `aarch64`.
- Exact cmdline: `quiet splash plymouth.ignore-serial-consoles plymouth.prefer-fbcon pmos_boot_uuid=<UUID> pmos_root_uuid=<UUID> pmos_rootfsopts=defaults modprobe.blacklist=msm,ubwc_config`.
- The exact `modprobe.blacklist=msm,ubwc_config` token occurs once.
- The kernel `module_blacklist=msm,ubwc_config` token is absent.
- `/sys/module/kernel/parameters/module_blacklist` reads `(null)`, the exact kernel's representation of the unset char-pointer parameter.
- Active extlinux SHA256: `9089c6d380235d069ac6a919c0af95e59d335b0e676ec605e6bc220ef36a95e2`.
- Active reviewed-DTB SHA256: `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`.
- `msm`, `ubwc_config`, and `panel_inx_ili9881c_800p` are absent.
- `/dev/dri/card0` is present and remains bound through simple-framebuffer/simpledrm.
- Reviewed MDSS, DSI, INX panel, custom 12 nm PHY, and simple-framebuffer nodes are present.
- Dmesg contains simpledrm initialization and no stock `msm-mdss` probe or prior `msm-mdss -22` failure.
- Focused journal messages mentioning “MSM Modem UIM” are unrelated modem-service retries, not the DRM/display module.
- Kernel SHA256 remains `a9bdef0b8aeb80231576b4859bd80d2fb7a7e0387bb594111309b4cfa5f7022d`.
- Initramfs SHA256 remains `9e28c0e0f3f8c121fcb03758c53ab0178a28c09505ab9690fbe0eae235e9af66`.
- The complete 780-file `/lib/modules/7.1.3-msm89x7` manifest is unchanged.

## Verifier note

The first verifier preserved `STAGE_B_BASELINE_FAIL` because it incorrectly expected the unset kernel char-pointer parameter to render as an empty string. The exact kernel source formats the NULL value as `(null)`. A non-overwriting semantic recheck preserved that explanation, reconfirmed the same boot and every invariant, and wrote the authoritative `STAGE_B_BASELINE_PASS` to `state/stage-b-baseline/verdict-final.txt`.

## Local probe-02 update

- `tablet/common.sh` now checks the live Stage B semantic baseline dynamically; it does not require the historical whole-file Stage A extlinux hash.
- `tablet/20-stage-b-preflight.sh` requires that baseline and verifies the patched/traced MSM ABI evidence.
- All 10 tablet shell files pass `sh -n`.
- Internal package `SHA256SUMS`, payload hashes, forbidden-payload scan, and MSM ABI metadata checks pass.
- Updated `display-probe-02.tar.gz` SHA256: `220f7500dde30db65643394f5432ba971276eebb3ed64e85d0ee36144f427fb4`.
- The updated package remains local and was not copied to the tablet.

## Evidence

- Backup-before-edit archive SHA256: `ab2c63fb3058139777155d005a4019282b709baf8c27ade4cb1880d703dc8439`.
- Installed-state archive SHA256: `31c8181ac9bce602a8fc56a11e9317d1fd36929ef89d12e1eb6d4cb160b236b6`.
- Final evidence archive: `outputs/stage-b-baseline-final-evidence.tar.gz`.
- Final evidence SHA256: `3a6e11514a0661bad05d2a189bfaffe02028ac499e1f8bceecb16885baaf5558`.
- Root-owned tablet state remains at `/root/tbx505x-display-probe-02/state/stage-b-baseline/`.
- Verified temporary transfer files under `/home/user` were removed after the off-tablet copies were checksum-matched.

No module was loaded or unloaded, `depmod` was not run, and there was no additional boot edit or reboot. The native Stage B probe was not run.

