# First hardware render test: PASS

2026-10-05 21:53:04–21:53:05 Europe/Istanbul, same boot. Bounded 30-second off-screen test completed in the first attempt; exit 0. No primary DRM node opened by the test, no DRM master acquisition, no scanout takeover.

Opened renderD128, queried MSM GPU/chip/GMEM params, created GBM/EGL surfaceless GLES context, compiled vertex/fragment shaders, allocated a 32x32 RGBA framebuffer, drew 16 red triangles over a blue background, waited with glFinish and read pixels. Center [255,0,0,255], corner [0,0,255,255]; glGetError=0. Vendor freedreno, renderer FD505. This tests actual shader execution and GPU completion, not just a renderer label.

Concurrent dmesg monitoring and final full dmesg captured. Concurrent-monitor/final kernel logs compare identically; initial-baseline to final changes are Goodix touchscreen I/O errors at uptime 1021–1024 s, before the render test at 1075.88 s; no new GPU fault, ring timeout, IOMMU fault or KMS kernel error was logged. Existing Phoc framebuffer remained on active native KMS. SSH available throughout. Brightness 735 and bl_power 0 unchanged. User: Display and brightness/backlight work normally.

Test implementation and wrapper are archived under scripts/. FPS not measured: this is a correctness probe, not a benchmark or long-duration stability validation.

Evidence: raw/01-live-inventory.txt (baseline/inventory), raw/02-live-details.txt (compositor/identity), raw/03-render-test.txt (concurrent kernel monitor and hardware test).
