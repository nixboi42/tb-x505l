# Readback and retained controls

New one-line TBX505X_TRACE: probe=12 stage=stock_timing_pre_video, issued in dsi_12nm_phy_enable before returning and before link/video start. Reads HS0STATE offset 0x1c8, TRAILSTATE 0x1cc and REQSTATE 0x1c0 from PHY base. Expected values 0x85/0x49/0x07. Missing or mismatching readback means STOP causal interpretation.

Unmodified Probe-10 diagnostics retain PLL/RCG snapshots, frame/line and first-error bounded observations, DSI FIFO/timeout status, MDP underrun/source address/stride, packet/DMA/IRQ state and existing PHY status. No additional heavy tracing. Older trace labels remain accurate provenance of retained instrumentation and do not identify this package as an older module.
