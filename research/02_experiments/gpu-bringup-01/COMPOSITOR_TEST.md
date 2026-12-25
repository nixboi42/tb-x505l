# Compositor acceleration: verified existing session

Phoc PID 5593 / Phosh active. Startup log: one GPU, DRM backend /dev/dri/card1 (msm), EGL driver msm, GL vendor freedreno, GL renderer FD505, GLES 3.1 Mesa 26.2.3. Open FDs include card1 and renderD128. This is native MSM scanout plus Adreno/Freedreno rendering in the current session.

Environment capture shows WLR_BACKENDS=drm,libinput. No WLR_DRM_DEVICES, WLR_RENDER_DRM_DEVICE or WLR_RENDERER override was found in the running compositor environment or inspected config paths. No software override or simpledrm proxy is needed by this session.

No compositor restart/reconfiguration performed. Native active scanout preserved after the off-screen test; user confirmed display and brightness/backlight normal. Existing startup atomic Resource busy and surface-layer warnings remain in raw logs; neither establishes a current GPU blocker.

Evidence: raw/01-live-inventory.txt (baseline/inventory), raw/02-live-details.txt (compositor/identity), raw/03-render-test.txt (concurrent kernel monitor and hardware test).
