# Exact permanent artifacts

Frozen package SHA256: `81268857338521071aa19dfb174e2173591de408c3757f5f72df4bdf75f1baf1`.

| Artifact | SHA256 | Canonical target |
|---|---|---|
| DTB | 4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d | /boot/sdm429-lenovo-tbx505x.dtb |
| MSM | cdae6297c19428f9421bbaaf831745b871396dd7a8fb2219079468c8a918ff74 | /lib/modules/7.1.3-msm89x7/kernel/drivers/gpu/drm/msm/msm.ko.zst |
| UBWC | 397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953 | /lib/modules/7.1.3-msm89x7/kernel/drivers/soc/qcom/ubwc_config.ko.zst |
| INX panel | 785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6 | /lib/modules/7.1.3-msm89x7/kernel/drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.ko.zst |

Module hashes identify decompressed ELF bytes, not compression wrappers. Local gate verifies complete existing package manifest, ELF64 AArch64, this_module=0x500 for all three, vermagic `7.1.3-msm89x7 SMP preempt mod_unload aarch64`, no MODVERSIONS. MSM and panel module-init KCFI=0x6fbb3035; UBWC has no init entry. Source identity remains RELATED_SOURCE.

Existing kernel stays a9bdef0b8aeb80231576b4859bd80d2fb7a7e0387bb594111309b4cfa5f7022d.
Existing initramfs: 9e28c0e0f3f8c121fcb03758c53ab0178a28c09505ab9690fbe0eae235e9af66.
Existing extlinux: 9089c6d380235d069ac6a919c0af95e59d335b0e676ec605e6bc220ef36a95e2.

Installed verified initramfs: bddce4ef553fdfe15e1d2f98b933edb16880c660bd2371a5b7f03d4916648d54.
Installed extlinux: d7c10e0534548af23d1c9b237b8b46137834793d1148d709c7a798de01faaa5f.

Exact archive inspection: FINAL_INITRAMFS_ANALYSIS.json. One copy of each fixed module; complete dependency metadata, included INX OF alias, no old module duplicates or display blacklist. INX inclusion override only adds packaging inclusion, not a startup insertion script or softdep. Normal distro first-stage load list still includes MSM; UBWC resolves through its dependency list. udev discovers the INX DSI child by `of:NpanelT(null)Cinx,ili9881c-800p`.

The stock DTB generated in the staging directory by boot-deploy was NOT installed. The reviewed boot DTB and kernel are unchanged. ARM64 kernel image_size=0x19a0000 (26,869,760 bytes); kernel + 19,747,281-byte initramfs + reviewed DTB remain below the documented 50 MiB lk2nd boot-memory limit. Actual archive size is recorded in FINAL_INITRAMFS_ANALYSIS.json.
