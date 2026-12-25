# Native MSM KMS

Existing accelerated Phoc/Phosh serves as the native-KMS equivalent evidence. Phoc startup uses MSM card1, finds DSI-1, creates Freedreno GLES renderer and modesets 800x1280 at 59.999 Hz. Post-render debugfs state retains enabled/active CRTC, DSI-1 routing, and 800x1280 XR24 framebuffer allocated by phoc. GPU test never changed KMS device selection or took display ownership.

Standalone kmscube is absent and was not installed/run. No full-screen test was started; first-pass GPU_ALREADY_WORKING stop condition was met by off-screen submission plus already-running accelerated native compositor. Do not describe this as a kmscube run.

Two Phoc startup atomic commit Resource busy messages at 21:38:31 and 21:38:48 predate the GPU test. Later native modesets and normal user-visible output succeed. No new atomic failure is logged during the GPU workload; existing startup messages are not evidence of a workload-induced display regression.

Evidence: raw/01-live-inventory.txt (baseline/inventory), raw/02-live-details.txt (compositor/identity), raw/03-render-test.txt (concurrent kernel monitor and hardware test).
