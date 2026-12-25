# Probe-06 scanout observations

INSTRUMENTATION-ONLY BEHAVIORAL DELTA. Operates on the actual DPU path for this MDP5-family MSM8937 display hardware. No behavior fix.

Trace prefix: TBX505X_TRACE: probe=06. Every new line includes monotonic ns, CPU and PID. Stages: atomic, connector, plane, fbdev_alloc, imageblit_before/after, sspp, lm_ctl, intf, dsi_video, mdss_display_irq, display_irq_preclear, vblank_control, dpu_commit_pm.

Correlate fbdev GEM identity/IOVA with selected SSPP layout address/readback, pitch and format; match plane/mixer/CTL/interface object IDs and routing. Compare pre/post enable, original flush-wait completion/error and natural VSYNC1/2/8 counts. DSI snapshots include CTRL/video/timings/FIFO/lane/error/clock state. Original command-path PLL/VCCA/OPP evidence remains present.

All register reads use original lifetime and powered driver paths; DSI snapshots skip when power_on is false. Snapshot frame/line/count-enable values are observations only. No counter enable, extra polling or wait is added. Eight-byte CPU glyph samples are bounded within screen_size and geometry; they are not a test pattern or framebuffer dump.

The colored point reported in Probe-05 remains observation-only, inside the LCD near an edge approximately 2cm from a corner, greenish and red while power held. Its presence does not prove correct scanout. Capture current screen observation separately without artificial rendering or power manipulation.
