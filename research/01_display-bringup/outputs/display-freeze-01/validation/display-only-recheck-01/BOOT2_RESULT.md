# Separately authorized retry: boot2

Classification: **DISPLAY_OTHER_FAILURE**. User reported the retry's native takeover as “blank”; no correct native image or visible brightness change was confirmed. No further retry, blank/unblank or brightness operation was performed.

Fresh boot:<UUID>. User explicitly requested “reboot and try again?” after boot1 dark-screen result and a separately authorized40 setter did not visibly recover the display. One additional agent reboot completed2026-10-05 16:08:30 +03, old uptime978.88. Baseline and exact clean package/ABI checks passed; SSH discovered/host-key verified at <LAN-IP>. Before MSM, the user saw the postmarketOS boot logo, dimmed around40% by visual impression; this is not a measured sysfs percentage.

The exact original package, reviewed DTB and clean modules were reused. Support/UBWC/panel all returned0. Exactly one MSM attempt at211.15–211.23 returned0. Native DRM/card1 initialized, msmdrmfb registered211.316990. No module unload/reload, source change or build.

Immediate pre-blank setter pair40→20→40:

| Operation | Completion monotonic seconds | os.write result | errno | State |
|---|---:|---:|---:|---|
|40→20|212.511423|3/3 bytes|0|DSI active, bl_power0|
|20→40|214.532604|3/3 bytes|0|DSI active, bl_power0|

Software setter success is NOT proof of visible brightness or image. User was explicitly asked to observe takeover and avoid button presses during this interval; reported “blank.” Exact visual failure edge/HS status/individual command-DMA raw state were not instrumented. No early FIFO-overflow, MDP-underrun or DSI-timeout message appears in preserved current-boot logs; that is not proof those hardware status bits are clear.

Passive final snapshot344.02: MDSS/DPU/DSI/PHY runtime active; DRM CRTC active/enabled; expected enabled VCO1713.6MHz, pixel71.4MHz, byte53.55MHz; TLMM GPIO4 high/panel reset60 high; DSI vdda/vddio/VCCA consumers enabled. No observed host-off EINVAL setter failure in this run. SSH remained usable.

Goodix: observational only, no error response or investigation. No touch pass criterion, reset/rebind/I2C scan/GPIO/regulator operation. Kernel logs preserve initialization/errors if present; no Goodix error appeared in the captured boot2 window. Actual_brightness was never read. Historical HS timeout remains NOT_SAMPLED/UNKNOWN and was not investigated.

Blank/unblank and post-unblank brightness: NOT RUN because visual initialization did not pass. Boot3: NOT RUN. Stop with current boot/module state left in place; host-only journal logger closed after evidence capture.

Sealed continuous kernel SHA256:7decb983413d961b42bacc773d573003c302f4a3049a12cb9162c9e0ad2f7f14. Tablet state archive SHA256:2d80b9436795e93bbe11b2cc66661945adb5eb238ce43c6db29e12ed7a43d87c. Full passive logs, snapshots, insertion receipts and syscall JSON are preserved alongside this report.
