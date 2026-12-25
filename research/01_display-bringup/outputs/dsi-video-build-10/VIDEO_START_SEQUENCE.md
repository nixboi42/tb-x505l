# Probe-09: existing video start sequence

Read-only audit of the accepted Probe-08 source and its preserved hardware logs. No source, build, tablet or start-order changes were made for this report. Source identity remains `RELATED_SOURCE`, not proven exact identity to the live stock kernel.

## Outcome

The current software commands the DSI controller into video mode **before** enabling the DPU interface timing engine. There is no observed software inversion in which the DPU timing enable precedes the DSI video-mode-enable command.

However, successful configuration and `enabled=true` are not a per-lane HS-ready handshake. This mode uses a **non-continuous clock**; software does not force the clock lane into continuous HS transmission and does not wait for an electrical HS-active acknowledgment from any lane before turning on timing. Upstream timing/pixel production can therefore begin without software having proven serial-side readiness. That possibility is **not proof of a start-order defect**, and no order change is justified by this audit alone.

The nearest safe observable packetizer command is the existing write of `CTRL.VID_MODE_EN` plus `CTRL.ENABLE` in `dsi_op_mode_config()`. Readback verifies the command/configuration. The subsequent `STATUS0.VIDEO_MODE_ENGINE_BUSY` transition after timing starts confirms a busy video engine, **not packets/bytes successfully drained or transmitted**. If a verified progress counter remains unavailable, report `PROGRESS_UNOBSERVABLE`.

## Exact accepted-tree references

All Linux source paths below have this exact prefix:

`/home/user/tbx505x/session-2026-09-27/dsi-video-build-08/source/`

The operative scanout driver is `drivers/gpu/drm/msm/disp/dpu1/`, including on this MDP5-family hardware. No inference from the separate legacy `mdp5` driver is used here.

| Reference | Exact path and decisive lines |
|---|---|
| Atomic push before flush | `drivers/gpu/drm/msm/msm_atomic.c:298` disables, `:299` programs planes, `:300` modeset enables; `:357` flushes only afterwards. |
| Modeset enable order | `drivers/gpu/drm/drm_atomic_helper.c:1773` CRTC enable, `:1775` bridge pre-enable, `:1777` encoder/bridge enable. |
| DSI bridge pre-enable | `drivers/gpu/drm/msm/dsi/dsi_manager.c:293` bridge power-on, `:299` host enable. |
| PHY then host then IRQ | `drivers/gpu/drm/msm/dsi/dsi_manager.c:223` PHY enable, `:227` host power-on, `:247` host IRQ enabled for panel communication. |
| Host power-on | `drivers/gpu/drm/msm/dsi/dsi_host.c:2786` runtime PM, `:2794` rate programming, `:2800` link-clock enable; `:2817` timing configuration, `:2818` controller software reset, `:2819` controller configuration/enable. |
| DSI mode configuration | `drivers/gpu/drm/msm/dsi/dsi_host.c:956` video configuration branch, `:975` VID_CFG0 write, `:979` VID_CFG1 write, `:1034` EOT write. |
| Lane/controller enable | `drivers/gpu/drm/msm/dsi/dsi_host.c:1043` clock-lane enable mask, `:1046` data-lane enable mask, `:1051` conditional continuous-HS-request block, `:1063` CTRL write. |
| Video run command | `drivers/gpu/drm/msm/dsi/dsi_host.c:2709` calls `dsi_op_mode_config`; definition `:1300`, VID_MODE_EN set `:1314`, ENABLE set `:1319`, CTRL write `:1322`. |
| Actual DPU video configuration | `drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c:1367` master physical encoder enable; `dpu_encoder_phys_vid.c:502` timing setup, `:513` pending INTF flush; `:535` explicitly defers actual CTL flush/timing start. |
| CTL flush before post-kickoff | `drivers/gpu/drm/msm/disp/dpu1/dpu_encoder.c:1664` CTL trigger_flush; `:1816` kickoff invokes it; `:2167` kickoff then `:2173` calls each physical post-kickoff hook. |
| DPU timing start | `drivers/gpu/drm/msm/disp/dpu1/dpu_encoder_phys_vid.c:718` invokes enable_timing(1); `dpu_hw_intf.c:281` writes INTF_TIMING_ENGINE_EN. |
| Frame/line observation | `drivers/gpu/drm/msm/disp/dpu1/dpu_hw_intf.c:339` frame count and `:340` line count; `:356` dedicated line-count accessor. |

These references were read from the accepted tree, not inferred from report summaries. Later Probe-09 insertion-only instrumentation can shift line numbers; this is explicitly the Probe-08 baseline audit.

## Existing sequence, with command versus readiness distinguished

1. `msm_atomic_commit_tail()` pushes planes/configuration, then invokes modeset enables. CRTC enable is part of this preparation, not the video interface timing-engine-start write.
2. The bridge pre-enable invokes `dsi_mgr_bridge_power_on()`. Single-DSI PHY reset/enable occurs first (`dsi_manager.c:166` and `:167`), then host power-on. PHY enable checks runtime PM/regulator/provider return values; the accepted 12 nm analog provider programs its existing analog configuration and returns zero (`dsi/phy/dsi_phy_12nm.c:590`, `:600`–`:628`). These returns do not prove every lane is electrically transmitting HS video. No behavior in this established path is reopened here.
3. Host power-on resumes runtime PM and completes existing clock setup before programming active/total/sync coordinates. `dsi_timing_setup()` computes active H/V starts (`dsi_host.c:1139`–`:1142`) and writes video timing registers (`:1223`–`:1239`). This is timing/packetizer configuration, not active stream production.
4. The existing reset precedes `dsi_ctrl_enable()`. That function programs RGB/traffic/BLLP/EoT settings, clock control and lane enables, then sets controller ENABLE. At this stage VID_MODE_EN is not set by the lane/controller-enable write itself.
5. `msm_dsi_host_enable()` invokes `dsi_op_mode_config(..., video_mode=true, enable=true)`, setting CTRL.VID_MODE_EN and CTRL.ENABLE. It then records `enabled=true` and the existing readback trace. There is no video-busy, lane-HS-active or packetizer-progress wait in this enable routine.
6. Panel preparation executes in the bridge chain while the host is available. The immutable reference panel has `prepare_prev_first=true`, so the panel requests predecessor pre-enable first. The panel bridge mirrors that flag and calls `drm_panel_prepare()`; generic bridge traversal respects it. This preserves the successful panel-command transport sequence; it is not re-investigated.
7. DPU encoder enable configures timing/routing and pending flush but leaves the physical encoder `DPU_ENC_ENABLING`. Its own comment states CTL flush and timing-engine enable are deferred to the framework (`dpu_encoder_phys_vid.c:535`–`:537`).
8. After modeset enables return, the commit flush reaches `dpu_kms_flush_commit()` (`dpu_kms.c:469`–`:479`), `dpu_crtc_commit_kickoff()` (`dpu_crtc.c:1128`, `:1134`) and the encoder CTL flush. Video has no separate physical `trigger_start` callback installed in its ops (`dpu_encoder_phys_vid.c:794`–`:810`); the decisive start is its post-kickoff timing enable.
9. `dpu_encoder_phys_vid_handle_post_kickoff()` enables DPU timing only when state is ENABLING. Existing Probe-08 diagnostics read state before that write, then start their observation buffer after it. The original path has no DSI per-lane-ready acknowledgment inserted between CTL flush and timing enable.
10. Hardware progresses through the first frame's vertical blanking to active start. The current DSI ACTIVE_V readback starts at line 16. The DPU/DSI programmed coordinates and advancing interface counters support that alignment, but the precise serializer payload start is not independently timestamped by the line counter.

Panel reference and bridge details are preserved at:

- `C:/Users/user/Documents/Codex/2026-09-27/files-pasted-by-the-user-we/outputs/scanout-investigation-01/source-snapshot/drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c:463` (mode flags), `:468` (prepare_prev_first).
- `/home/user/tbx505x/session-2026-09-27/dsi-video-build-08/source/drivers/gpu/drm/bridge/panel.c:129` (panel prepare), `:302` (flag mirror).
- `/home/user/tbx505x/session-2026-09-27/dsi-video-build-08/source/drivers/gpu/drm/drm_bridge.c:966`–`:998` (ordered predecessor pre-enable).

## HS clock request: why lane_ctrl=0 is consistent with the actual mode

The panel's `VIDEO | VIDEO_BURST | CLOCK_NON_CONTINUOUS | LPM` mode is `0xc03`. Probe-08 captured this exact value. `MIPI_DSI_CLOCK_NON_CONTINUOUS` is BIT(10) (`include/drm/drm_mipi_dsi.h:136`).

The host sets `CLKLN_HS_FORCE_REQUEST` only inside `if (!(flags & MIPI_DSI_CLOCK_NON_CONTINUOUS))` (`dsi_host.c:1051`–`:1058`). Therefore, for this actual mode, **that software force-request block is intentionally not executed**. The captured `lane_ctrl=0` is consistent with non-continuous-clock operation and is not, by itself, an omitted-clock-request defect.

For the continuous branch, `msm_dsi_phy_set_continuous_clock()` only delegates an optional provider configuration operation (`dsi/phy/dsi_phy.c:827`–`:832`). The accepted custom 12 nm provider has no set_continuous_clock callback (`dsi_phy_12nm.c:644`–`:648`). Neither path returns a documented all-lanes-HS-active acknowledgment.

The known host register definitions expose enable/request configuration, STOP and ULPS_ACTIVE_NOT. Absence of STOP does **not** establish HS_ACTIVE. The 12 nm HSTX control values likewise describe configuration rather than a verified electrical state vector. Probe-09 should not label those values as true HS-active readback.

## Probe-08 hardware chronology confirms commanded-before-input

Source: `C:/Users/user/Documents/Codex/2026-09-27/files-pasted-by-the-user-we/outputs/native-stage-b-07/kernel-live.log`. Captured `ns` fields are used below; printk/journal timestamps are unsuitable for the deferred buffer's event timing.

| Captured time (ns) | Observation | Raw-log line |
|---:|---|---:|
| 370520347293 | Host enabled; CTRL=1f3 (video/controller/lane enable), STATUS=0, lanes=1f1f, lane_ctrl=0, FIFO=11111000. | 72 |
| 370751342378 | DPU encoder configuration complete, timing=0, frame/line=0/0. | 840 |
| 370751738911 | Before timing enable, timing=0, frame/line=0/0; CTL flush submitted. | 859 |
| 370751763339 | Before timing enable, DSI CTRL=1f3, STATUS=0, FIFO clean, lanes stopped/not-ULPS. | 860 |
| 370751799018–370751822665 | First after-enable buffered sample: frame1 line1–2, video busy STATUS=8, FIFO clean, timeout=0. | 892 |
| 370751837354 | Timing=1, frame1 line3, CTL flush readback=0. | 863 |
| 370751858240 | Video busy STATUS=8, FIFO clean, lane status=1f1f. | 864 |
| 370751986373 | Last observed clean FIFO at buffered frame1 line15–16. | 897 |
| 370752009239 | First observed all-lane overflow flags at buffered frame1 line17, timeout=0. | 898 |

Host-enable readback precedes the first after-input buffered sample by approximately **231.452 ms**. This disproves an observed *software-command* race where video enable happens after timing starts in this run. It does not prove serial-side HS readiness at active entry, continuous data draining, or a correct burst budget.

Video busy is already asserted in vertical blanking, well before the first active line. Therefore its assertion is useful as an engine-start indication but cannot be equated with successful first-active long-packet transmission. FIFO overflow occurs while the video engine is busy; it is not evidence that the video run command was absent.

## What upstream-before-TX means here

- **Command order:** DSI is configured/commanded first, then CTL/timing start. Established by exact source and Probe-08 traces.
- **Electrical readiness order:** unknown. No verified all-lane-HS-active condition is sampled or awaited before active pixel delivery.
- **Potential dynamic interval:** non-continuous-clock video can request/transit into HS around the active burst. A serial-side drain delay or inadequate instantaneous capacity can exist even though the run command was long established. These are competing hypotheses, not outcomes proven by software order.
- **What is not justified:** adding a wait, forcing lanes/clock, moving timing enable, clearing FIFO, or changing packetization. This task authorizes observation only.

## Nearest observational transition for Probe-09

Use a small fixed diagnostic record at existing `dsi_op_mode_config()` enable boundaries: immediately before its original CTRL write and readback afterwards, with captured timestamp, intended control value, actual CTRL and STATUS0. If desired, add the already-verified LANE_CTRL/LANE_STATUS readback at this **one-time start boundary**, not every ultra-light edge sample. Preserve the original write/order/return exactly; defer printing so start timing is not perturbed by synchronous printk.

At the existing DPU timing-enable boundary, retain one safe pre/post snapshot of the command/configuration and current frame/line, then target the tiny FIFO edge detector around lines14–19. The fast path does not need to repeatedly read packetizer configuration to prove that its run command remains set.

Classify evidence in two distinct layers:

- `COMMANDED_TO_RUN`: original CTRL write/readback sets VID_MODE_EN and ENABLE before MDP timing start.
- `ACTIVE_BUT_PROGRESS_UNKNOWN / PROGRESS_UNOBSERVABLE`: video busy is observed, but no verified ordinary-video packet/chunk/byte progress counter exists in the audited definitions.

A register audit by the parallel assigned register reviewer can refine the second layer if it finds a documented non-destructive progress indicator. Do not invent such semantics from the current software `enabled` flag, video busy, frame progression, VIDEO_DONE, FIFO flags or lane STOP bits.

This report proposes **only diagnostic records**, not a changed start sequence. It does not reopen the successful command transport, VCCA, PLL, runtime PM, Probe-05 clock workaround or established DPU route.

## Downstream comparison scope

Earlier preserved reports cite generic Qualcomm downstream host code, but no cached downstream start-sequence implementation was located in the accessible portable handoff/session source during this audit. No vendor delay or readiness behavior has been imported as a fact about this accepted tree or the TB-X505X stock kernel. The independent register/packetizer audit may preserve a primary-source comparison separately; exact existing order above is based on the local accepted implementation and Probe-08 evidence.
