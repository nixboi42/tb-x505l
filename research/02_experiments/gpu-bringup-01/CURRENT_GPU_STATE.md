# Current GPU state

Same successful display boot <UUID>, kernel 7.1.3-msm89x7 AArch64. Phase 0 capture precedes render testing. lsmod, uptime, full dmesg, udev, DRM sysfs/debugfs, deployed module/package hashes and modinfo are preserved.

card1 (226:1) is native MSM KMS; DSI-1 advertises 800x1280. renderD128 (226:128) is the real render node of this same DRM instance, with component GPU 1c00000.gpu bound to adreno. Both by-path links use platform-1a01000.display-controller. A display-parent path for the render node is expected for the unified instance and does not imply a software/proxy GPU.

GPU probe, firmware load, ring completion and hardware GLES are verified. Phoc owns card1 and renderD128 file descriptors and logs GLES acceleration. Initial inventory caught ordinary screen-off (bl_power 4); before/after GPU testing the native CRTC was active and bl_power 0. User subsequently confirmed display/brightness/backlight normal.

The on-disk deployed payload and package hashes match the known-good identities, and same-boot insertion record has rc 0. Hashing that payload is not a byte-for-byte hash of loaded relocated kernel memory; no module replacement was attempted.

Evidence: raw/01-live-inventory.txt (baseline/inventory), raw/02-live-details.txt (compositor/identity), raw/03-render-test.txt (concurrent kernel monitor and hardware test).
