# Live tablet baseline summary

Captured read-only on 2026-09-27/28 and stored in WSL at `/home/user/tbx505x/session-2026-09-27/tablet-baseline/live-2026-09-27/`.

- Kernel: `7.1.3-msm89x7`; architecture `aarch64`.
- Device: Lenovo Tab M10 HD; compatibles `lenovo,tbx505x`, `qcom,sdm429`.
- Display: simpledrm/simple-framebuffer owns `/dev/dri/card0`.
- Native modules: `msm` unloaded; `ubwc_config` unloaded.
- Extlinux: flat DTB selection via `fdtdir /`.
- Active DTB: `/boot/sdm429-lenovo-tbx505x.dtb`, SHA256 `f1e33bf16e6a35e945ff2bf205817f014208f94598d93600d4c27df8b5ef0637`.
- Reviewed Stage A DTB (local only): `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`.
- Read-only copies preserved locally: active DTB, stock `msm.ko.zst`, stock `ubwc_config.ko.zst`, plus decompressed inspection copies.
- Final unchanged-state recheck: PASS at 2026-09-28 19:31 +03.
- No files were created and no state was changed on the tablet.
