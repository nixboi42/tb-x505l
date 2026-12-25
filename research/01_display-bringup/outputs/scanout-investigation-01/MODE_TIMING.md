# Mode and transport validation

The **actual live DRM mode/adjusted mode snapshot is missing**. Below is the panel's sole preferred source mode, corroborated by observed DSI requested pixel rate, not a recovered full active-state dump.

| Field | Panel source value |
|---|---:|
| hdisplay | 800 |
| hsync_start | 846 |
| hsync_end | 858 |
| htotal | 904 |
| vdisplay | 1280 |
| vsync_start | 1300 |
| vsync_end | 1302 |
| vtotal | 1316 |
| hfront / hsync / hback | 46 /12 /46 |
| vfront / vsync / vback | 20 /2 /14 |
| mode clock | 71,379 kHz |
| nominal refresh | 60 Hz |
| calculated source refresh | 59.9992939183 Hz |
| measured CCF-visible pixel clock | 71,400,000 Hz |
| calculated refresh at rounded clock, assuming same totals | 60.0169459612 Hz |

Mode initializer at panel.c:336–348 supplies no explicit DRM_MODE_FLAG_PHSYNC/NHSYNC/PVSYNC/NVSYNC; initialized flags are0. Do not invent a measured polarity. Width/height135x217 mm; rotation180 from DT is orientation metadata, not proof that a rotation transform was applied to the plane.

Observed power_rate: req_pixel71379000, got_pixel71400000; req_byte53534250, got_byte53550000; PLL VCO1713600000. RGB888/four lanes implies byte clock pixel*24/(8*4), matching53534250. Rounded pixel rate differs0.0294%, not prima facie evidence of wrong porches. Actual line/frame counters must corroborate timing.

Reviewed DT supplies panel identity, lanes and orientation; no panel display-timings block overrides these porches in the inspected final panel node. It deliberately describes MSM8937-compatible display hardware. That does not change the panel's source mode.

Historical command comparison establishes209/209 stock command matches. **It does not establish stock timing/flags matches.** No independently recovered stock porch/polarity/transport-timing table is present in the inspected Probe-05 evidence/package or the local source references used here. The file named stock-dtb-reference.txt records a VM postmarketOS DTB hash and boot config, not a stock Android panel-timing dump. Accordingly stock-mode equality is unverified; do not label these values stock-confirmed.

No proven incorrect porch, sync width, polarity, lane count, bpp, pixel format or DSI flags emerges from preserved live evidence. Record both DRM mode and adjusted_mode, cached physical-encoder mode, DSI host mode, VID_CFG, INTF timing and panel/DT flags next time. Timings remain unchanged.
