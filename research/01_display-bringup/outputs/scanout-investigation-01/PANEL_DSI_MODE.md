# Panel transport and video-start ordering

Actual panel source: `source-snapshot/drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c:461–468`.

- Four lanes; MIPI_DSI_FMT_RGB888,24 wire bits/pixel.
- MIPI_DSI_MODE_VIDEO | MIPI_DSI_MODE_VIDEO_BURST.
- MIPI_DSI_CLOCK_NON_CONTINUOUS | MIPI_DSI_MODE_LPM.
- No VIDEO_SYNC_PULSE, VIDEO_HSE or NO_HFP/NO_HBP/NO_HSA flags in the initializer.
- This is **burst video**, not command-mode scanout and not non-burst sync-pulse/sync-event. dsi_get_traffic_mode selects BURST_MODE before considering the other options.
- LPM governs initialization command transmission. Brightness callbacks temporarily clear LPM, issue large brightness write, then restore it. Successful high-speed brightness is not a sustained-frame test.

Reviewed DT panel compatible is inx,ili9881c-800p, rotation180 degrees; DSI endpoint data-lanes0,1,2,3. DT does not override the driver's transport flags with an alternate panel video mode.

## Source-derived first-modeset order

Panel has prepare_prev_first=true; bridge/panel.c:302 forwards it into bridge pre-enable ordering. Within msm_atomic_commit_tail:

1. Prepare hardware/commit, commit plane state and CRTC modeset enable.
2. Bridge pre-enable: DSI manager powers PHY/host, programs timing and enables DSI video mode; downstream panel prepare follows.
3. Panel prepare executes the unchanged initialization, including sleep-out,36 00, and final29 00 display-on. This panel driver has no separate panel .enable callback doing29.
4. DPU encoder atomic enable configures video interface and marks physical encoder ENABLING. Panel bridge enable calls drm_panel_enable, which performs generic backlight enable; brightness211 follows naturally.
5. MSM acquires vblank reference, flushes the commit; dpu_kms_flush_commit -> dpu_crtc_commit_kickoff -> encoder kickoff. dpu_encoder_phys_vid_handle_post_kickoff enables INTF timing **after CTL flush** when ENABLING.
6. Commit completion waits and vblank/frame callbacks should establish flow.

Anchors: msm_atomic.c:213–323; drm_atomic_helper.c:1770; dsi_manager.c:278–313; dsi_host.c:2597–2616; dpu_encoder_phys_vid.c:650–669. This is the source order, not an observed complete Probe-05 commit trace.

DSI CTRL's VID_MODE_EN is set in bridge pre-enable **before29**. The display engine's continuous pixel supply should begin with later INTF timing enable **after panel preparation and display-on**. Enabling a DSI mode bit while no MDP interface is sending pixels is not equivalent to a visible video stream.

Current evidence proves early control enable and command success. It does not prove post-panel INTF start or actual pixel transmission. Next trace must separately time host enable, panel prepare return, encoder atomic enable, CTL flush and post-kickoff INTF enable.
