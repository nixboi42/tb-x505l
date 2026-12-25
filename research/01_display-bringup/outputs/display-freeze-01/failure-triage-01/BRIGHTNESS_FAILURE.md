# Brightness failure: measured versus inferred

Measured historical request: `printf '20\n' > /sys/class/backlight/1a94000.dsi.0/brightness`; previous40/max4095. Functional transcript ends at UNBLANKED23:41:26; shell returns1 before BRIGHTNESS_DOWN and before the40 restore. Exact write errno and stderr were not saved: **UNKNOWN**, not automatically ETIMEDOUT/EIO/EINVAL.

Source path:

`brightness_store → backlight_device_set_brightness → backlight_update_status → inx_ili9881c_800p_bl_update_status → mipi_dsi_dcs_set_display_brightness_large → MIPI DSI transfer → dsi_host_transfer → (if powered) msm_dsi_manager_cmd_xfer / prepare / DMA`.

The core caches props.brightness20 BEFORE callback completion; passive later brightness20 proves neither accepted panel command nor hardware luminance. `backlight_get_brightness` returns0 if blank/powerdown: with captured bl_power4 the callback may request DCS51 value0, not20. Exact effective historical payload is UNKNOWN.

The panel callback clears device MIPI_DSI_MODE_LPM, requests DCS51, and on negative return exits without restoring that flag. This is identical to frozen Probe-12 panel code, not a cleanup change. The DSI host rejects `!power_on` with-EINVAL BEFORE manager prepare, runtime references, rate operations and DMA. Thus a software brightness request while the host is off can fail without a wire command or clock failure.

At pre-test uptime600.50 and triage1391: bl_power4 and pixel/byte/PLL enable counts0. Triage DSI and DPU runtime_status suspended, DRM CRTC enable0/active0. These observations support host-off rejection; they do not sample the exact failing write at~659.5. fb0 blank0 is a cached fbdev property, not proof a compositor-driven CRTC stayed on after the image returned.

Exact write errno, host power_on at that instant, actual DSI issuance, DMA completion, PM reference return and transient clock state remain UNKNOWN. No clean DMA-timeout/error is logged. Known-good Probe-12 recorded brightness51 command IRQ-DONE at535.075250 after touch onset; a latched HS flag did not universally prevent DCS brightness. No brightness retry was made. Separate actual_brightness getter EINVAL during collection MUST NOT be substituted for the historical write errno; see METHODOLOGY.
