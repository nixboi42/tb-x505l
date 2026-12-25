# Vblank and frame-done: boot attribution first

**Zero vblank/frame timeout records are present in the available Probe-05 continuous stream.** This is not proof that no later timeout occurred: full post-probe dmesg and tablet snapshots were not retrieved. No particular current-run CRTC, IRQ mask failure, frame counter stall or missing raw VSYNC can be assigned from this evidence.

The timeout examples preserved in the Probe-05 bundle are in `build-provenance/pre-reboot-tablet-02.txt`, explicitly OLD Probe-04 boot `<UUID>`. They include:

```text
[  467.369702] [drm:dpu_encoder_phys_vid_wait_for_commit_done:545] [dpu error]vblank timeout: 40020840
[  467.403014] [drm:dpu_encoder_frame_done_timeout:2731] [dpu error]enc35 frame done timeout
```

These old records can identify source semantics, not prove the same failure survived Probe-05. Encoder35 is not a recovered Probe-05 encoder/CRTC ID.

## Meaning of each relevant timeout class

- `dpu_encoder_phys_vid_wait_for_commit_done`: waits up to50 ms for **CTL_FLUSH register to become0**, then prints its residual value and returns -ETIMEDOUT. The old0x40020840 is a pending-flush bitmap, not raw vblank IRQ status or a DSI error register. This message alone cannot distinguish absent scanout from mask/IRQ/callback/flush-state problems.
- `dpu_kms_wait_for_commit_done`: logs the returned-110. It propagates/report-correlates the preceding wait, not a new hardware IRQ failure.
- `dpu_encoder_frame_done_timeout`: software timer while frame_busy_mask remains pending; reports frame error and snapshots. It is not an assertion of a specific missing physical IRQ bit.
- `dpu_encoder_phys_vid_wait_for_tx_complete`: waits on pending_kickoff_cnt through VSYNC IRQ helper. The helper has timeout-path status checking/callback handling. A failure here must be correlated with raw status, callback counters and pending state, not inferred from the word timeout.

Anchors: dpu_encoder_phys_vid.c:505–551; dpu_encoder.c:461–531,2710–2737; dpu_kms.c:491–540.

## Actual interrupt chain to observe

Reviewed MDSS parent is GIC SPI72, level-high. Display child hwirq0 dispatches to the display core. DSI command child is hwirq4; proven command DONE delivery through that child does not prove display-child/VSYNC delivery. Linux virtual IRQ numbers and current CRTC ID remain missing.

MSM8937 DPU catalog's DSI0 interface is INTF1. It declares top0 interrupt **VSYNC bit27**, underrun bit26. INTF2/DSI1 has VSYNC29/underrun28; do not use these for host0. Command-mode pingpong DONE8/9 and rdptr12/13 are not the video-mode VSYNC event.

The display interrupt implementation reads INTR_STATUS and INTR_EN, performs the existing clear, then masks status and dispatches callbacks. Next trace should record the **already-read pre-mask status**, enable mask and callback result before information is cleared. No instrumentation writes or change to clear/mask ordering.

Capture selected CRTC/encoder/INTF IDs, vblank_refcount, registration/enable return, Linux IRQ entry counter, callback count, DRM vblank count, vsync_cnt, pending_kickoff_cnt, CTL_FLUSH and INTF timing/count registers at first kickoff and existing completion/timeout boundaries. Bounded first2–3 IRQ records suffice; aggregate later counts.

## Discrimination

| Observation | Supports, but does not by itself prove |
|---|---|
| Timing disabled or frame/line counts static after enabled first commit | Display engine not scanning / failed interface start |
| Counts advance, pre-mask VSYNC asserts, corresponding enable bit0 | IRQ-mask problem |
| Counts advance, status/mask correct, no parent/core entry | IRQ delivery/MDSS routing problem |
| Core entry occurs but callback/pending state does not progress | Callback/refcount/completion integration problem |
| MDP counts advance but DSI video activity/errors disagree | DSI pixel/video handoff |
| Counts/VSYNC/video healthy, pixels stay black | Framebuffer content/plane composition or panel timing/acceptance |

No row is selected by current Probe-05 evidence. A missing error log is not a positive frame-success measurement.
