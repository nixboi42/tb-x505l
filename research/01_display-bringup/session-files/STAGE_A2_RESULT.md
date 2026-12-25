# TB-X505X Stage A2 Result

## Verdict

**STAGE_A2_PASS**

Stage A2 established the intended clean baseline: the reviewed DTB is active, the early kernel module blacklist is effective, stock `msm` and `ubwc_config` are absent, and `/dev/dri/card0` remains operational through `simple-framebuffer`/simpledrm.

## Boot provenance

- The planned clean reboot was requested at `2026-09-28T20:52:03+03:00`; SSH first returned at `2026-09-28T20:53:29+03:00`, and preliminary Stage A2 checks passed.
- Before the full evidence capture could finish, the tablet exhausted its battery. The user reported and initiated the subsequent boot on 2026-09-29. No additional boot-configuration change was made.
- Final verification boot ID: `<UUID>`.
- Full verifier capture time: `2026-09-29T20:45:23+03:00`.
- Kernel/architecture: `7.1.3-msm89x7`, `aarch64`.

## Verified state

- `/proc/cmdline` contains exactly one `module_blacklist=msm,ubwc_config`.
- Live kernel blacklist parameter: `msm,ubwc_config`.
- Active flat DTB: `/boot/sdm429-lenovo-tbx505x.dtb`.
- Active DTB SHA256: `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`.
- Extlinux retains `fdtdir /` and the expected flat-DTB boot arrangement.
- Installed `extlinux.conf` SHA256: `e9a8ff2a2c63184fc6f558dc6fa6b5791262da6e72da191bdc7e25557fc4a8ce`.
- Pre-change `extlinux.conf` backup SHA256: `d7c10e0534548af23d1c9b237b8b46137834793d1148d709c7a798de01faaa5f`.
- `msm`: not loaded; `/sys/module/msm` absent.
- `ubwc_config`: not loaded; `/sys/module/ubwc_config` absent.
- `/dev/dri/card0`: present; driver resolves to `../../../bus/platform/drivers/simple-framebuffer`.
- Dmesg confirms simpledrm initialization and its fb0 framebuffer.
- Live reviewed-DTB nodes are present with exact compatibles: `qcom,mdss`, `qcom,mdss-dsi-ctrl`, `inx,ili9881c-800p`, `qcom,dsi-phy-12nm`, and `simple-framebuffer`; the expected enabled nodes report `okay`.
- The prior `msm-mdss 1a00000.display-subsystem: probe with driver msm-mdss failed with error -22` message occurs zero times in the final boot.
- Dmesg records `Module ubwc_config is blacklisted`. No explicit `msm` rejection line is required because module absence is independently proven.
- Fixed dependency-cycle warnings remain for the reviewed display graph. They are firmware-link ordering warnings, not module insertion or driver-probe failures, and are not fatal to Stage A2.
- Kernel SHA256: `a9bdef0b8aeb80231576b4859bd80d2fb7a7e0387bb594111309b4cfa5f7022d`.
- Initramfs SHA256: `9e28c0e0f3f8c121fcb03758c53ab0178a28c09505ab9690fbe0eae235e9af66`.
- The complete 780-file `/lib/modules/7.1.3-msm89x7` manifest matches the pre-reboot manifest.
- The retained rootfs blacklist still contains only `blacklist msm`.

## Recovery and evidence

- Tablet Stage A2 state: `/root/tbx505x-display-probe-02/state/stage-a2/`.
- Tablet Stage A stock-DTB backup: `/root/tbx505x-display-probe-02/state/stage-a/stock.dtb`.
- Stock-DTB SHA256: `f1e33bf16e6a35e945ff2bf205817f014208f94598d93600d4c27df8b5ef0637`.
- Off-tablet pre-change snapshot SHA256: `39de8632a5c29c80e726e95ef34faacc2c3eb5fa4e3c7c0d82e51748a43b901d`.
- Off-tablet Stage A2 backup-before-edit archive SHA256: `df2a0099313fa95187331c1d67e9697d4312cd9c421d813ee2ef8d56d980a733`.
- Off-tablet Stage A2 installed-state archive SHA256: `64139824b5dd484f7c20c65bfdcac06ac1cf697c70e23350ce73cfebf3ce5fa1`.
- Final off-tablet evidence bundle: `/home/user/tbx505x/session-2026-09-27/stage-a/stage-a2-final-evidence.tar.gz`.
- Final evidence SHA256: `363bde99681d666362118453dc441ce8ea1d6c306326a5909ac3a45cca440ec4`.
- The final bundle was checksum-matched against the tablet source and passed a complete gzip/tar listing check. Temporary transfer files in `/home/user` were removed after verification; the root-owned Stage A/Stage A2 state and backups remain intact.

Stage B was not run.
