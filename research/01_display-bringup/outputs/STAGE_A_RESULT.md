# TB-X505X Stage A result

## Verdict

**STAGE_A_FAIL**

The reviewed DTB booted and the tablet returned to ping and SSH, but Stage A's mandatory module-state condition failed: the stock `msm.ko.zst` and `ubwc_config.ko.zst` were loaded despite `/etc/modprobe.d/tbx505x-display-probe-02.conf` containing `blacklist msm`.

## Timeline

- Pre-mutation recheck: `2026-09-28T19:43:59+03:00` — PASS.
- Stage A install: `2026-09-28T19:51:47+03:00` through `19:51:52+03:00`.
- Reboot requested: `2026-09-28T19:56:35+03:00`.
- SSH confirmed after reboot: `2026-09-28T19:58:04+03:00`.

## Post-boot state

- Kernel: `7.1.3-msm89x7`, unchanged.
- Architecture: `aarch64`, unchanged.
- Active DTB: `/boot/sdm429-lenovo-tbx505x.dtb`.
- Active DTB SHA256: `4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d`.
- Display: simple-framebuffer remains bound to `/dev/dri/card0`.
- Live DT nodes: MDSS, DSI0, `inx,ili9881c-800p` panel, custom 12 nm PHY, and simple-framebuffer are present.
- Loaded unexpectedly: stock `msm` and stock `ubwc_config`.
- Stock MSM path: `/lib/modules/7.1.3-msm89x7/kernel/drivers/gpu/drm/msm/msm.ko.zst`.
- New dmesg failure: `msm-mdss 1a00000.display-subsystem: probe with driver msm-mdss failed with error -22`.
- SSH remained reachable after verification.

## Rollback evidence

- On-tablet package: `/root/tbx505x-display-probe-02`.
- On-tablet rollback DTB: `/root/tbx505x-display-probe-02/state/stage-a/stock.dtb`.
- Rollback DTB SHA256: `f1e33bf16e6a35e945ff2bf205817f014208f94598d93600d4c27df8b5ef0637`.
- Off-tablet installed-state archive SHA256: `4df12310f592179c099557aa4922ceb11712d3eefdd65a36b89791b9d8496c01`.
- Off-tablet complete failure-evidence archive SHA256: `e671dd28dd9ed3a91818167adaa4f325d2b5c313c9d621a958165fa7853bd846`.

Stage B was not run. No custom module was loaded, no module was unloaded, no depmod was run, and no rollback was applied.
