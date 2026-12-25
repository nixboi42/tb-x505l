# Display-only test boot1

Classification: **DISPLAY_OTHER_FAILURE**. Correct visible image was not confirmed; user reported no image/backlight at observation. Initial onset is UNKNOWN, not proven dark throughout startup. This is not a reproduced brightness-setter errno failure.

Fresh boot:<UUID>, discovered/host-key verified at <LAN-IP>. Fresh baseline, exact production package, ABI0x500/KCFI/MODVERSIONS and unchanged boot/module-tree gates passed. Agent issued only the originally authorized reboot before this test; long wall-clock gap before reconnection means physical reboot history outside agent control is not asserted.

Clean package:f69a228edc0686b907dd7aa003996a058c22180d85760175e2535540796e98ff. MSM:03e6215e182195bf99d67ed5c34471b08796f45c1a9423e875bb058d09c8473a. Support operations and exact-path clean UBWC/panel/MSM insertions all rc0. Exactly one MSM attempt at uptime424.23–424.32; DRM minor1 initialized424.445013, msmdrmfb424.461749.

Pre-blank brightness40→20→40 passed: write3/3 bytes, errno0, at425.581251 and427.602727; DSI active and bl_power0. This pair occurred immediately after native registration and before any agent-controlled blank/unblank. No control write to actual_brightness; its getter was never read.

User first reported “no image, no backlight.” Clarification: “i looked at the screen and it was blank, tried to press power on and nothing happened.” User is unsure whether an image appeared earlier. Agent stopped the planned sequence; blank/unblank and post-unblank pair were NOT RUN. The user power-button observation is an uncontrolled external action, not a scripted blank/unblank result.

User explicitly requested an additional original-value setter write. One extra40 write at740.747041 returned3/3 bytes, errno0, DSI active/bl_power0; user still reported nothing visible. No further brightness retry occurred.

Passive snapshots503/633/644 show native DRM CRTC enabled/active, DSI/DPU/PHY runtime active, pixel71.4MHz/byte53.55MHz/VCO1713.6MHz enabled, GPIO4 high and panel-resetGPIO60 high; DSI vdda/vddio/VCCA consumers enabled. GPIO capture includes multiple controllers; only first TLMM GPIO4 is the backlight-enable pin. These software states do not establish actual light/pixels or panel command reception.

No early FIFO overflow, MDP underrun or DSI timeout message was logged in preserved current-boot evidence. Raw HS-timeout flag was NOT SAMPLED/UNKNOWN; no diagnostics added. Individual command DMA/DONE is not exposed in production logs: API success, no independently captured DMA state. SSH stayed usable. Goodix is observational only; no error response/investigation/reset was undertaken.

Before the separately requested new retry, full passive logs/state and tablet result files were preserved off-tablet. Host logger closed by Ctrl-C, affecting only the logger process; no module unload/display manipulation. Sealed kernel log SHA256:fa0ce194e47ef4dc311e826036de91146c98a24aef0f02810aa169dd56bc4d14. Tablet state archive SHA256:431be3abad11f09e934232930433f0f93dd85a60ae61bb5a7de57e90bf57fdc1.

User next asked “reboot and try again?” Agent treats this as a new bounded authorization for one additional reboot and one identical-stack attempt, not an automatic reproducibility continuation or authority for further retries/patches/Goodix/GPU work.
