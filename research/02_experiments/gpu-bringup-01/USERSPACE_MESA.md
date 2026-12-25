# Mesa userspace

Installed Mesa EGL/GLES/GBM, Gallium DRI and libdrm Freedreno libraries. Current hardware context reports EGL 1.5, vendor Mesa Project; GLES 3.1 Mesa 26.2.3; GL vendor freedreno; renderer FD505. Phoc independently logs EGL driver msm and the same GL vendor/renderer.

Selected render node was explicitly /dev/dri/renderD128 opened O_RDWR; GBM device and EGL GBM platform initialized with a surfaceless context. No driver override or forced software rendering was applied. Mesa's renderer string is literally FD505 rather than spelling Freedreno/Adreno; GL_VENDOR=freedreno, EGL driver msm and verified drawing establish the hardware path. Neither llvmpipe nor softpipe was selected.

eglinfo/glxinfo/kmscube/glmark2-es2-drm/weston-simple-egl/drm_info/modetest were absent. Existing Python3 ctypes plus installed libraries supplied the bounded test; no tablet packages were installed. A project-local SSH library was installed on the Windows PC solely for transport.

Evidence: raw/01-live-inventory.txt (baseline/inventory), raw/02-live-details.txt (compositor/identity), raw/03-render-test.txt (concurrent kernel monitor and hardware test).
