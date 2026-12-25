# Flags 0xc03

Exact definitions: accepted `include/drm/drm_mipi_dsi.h`. Panel initializer: `drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c`. The observed value equals that initializer.

| Bit | Symbol | State / effect |
|---|---|---|
| 0 | MIPI_DSI_MODE_VIDEO | Set: video scanout |
| 1 | MIPI_DSI_MODE_VIDEO_BURST | Set: selects traffic mode2 |
| 2 | MIPI_DSI_MODE_VIDEO_SYNC_PULSE | Clear |
| 3 | MIPI_DSI_MODE_VIDEO_AUTO_VERT | Clear |
| 4 | MIPI_DSI_MODE_VIDEO_HSE | Clear: host does not request pulse-HSA-HE |
| 5/6/7 | VIDEO_NO_HFP / NO_HBP / NO_HSA | Clear: corresponding horizontal power-stop bits not requested |
| 9 | MIPI_DSI_MODE_NO_EOT_PACKET | Clear: TX EoT append requested |
| 10 | MIPI_DSI_CLOCK_NON_CONTINUOUS | Set: no forced continuous HS clock-lane request |
| 11 | MIPI_DSI_MODE_LPM | Set: default command transfers use LP |

LPM is not a request to carry the continuous RGB video stream in LP. Brightness callbacks temporarily clear it for HS command transmission and restore it; command success cannot certify continuous video. EoT is not a positive EOT flag here: it is enabled by the absence of NO_EOT_PACKET. This panel has four lanes/RGB888, not a command-mode or RGB666 framebuffer transport.

Host control readback0x1f3 enables host, video engine, four data lanes and clock. VID_CFG0 agrees with burst/RGB888/BLLP settings; LANE_CTRL0 agrees with no forced clock lane; lane swap0 agrees with0123 order. EOT_PACKET_CTRL itself was not sampled, so the EoT conclusion is source-programming based.

Result: no flag-to-current-driver mismatch found. Whether burst, BLLP power stop, EoT or noncontinuous clock differs from actual stock panel configuration remains unverified (STOCK_VIDEO_COMPARISON). A mode/HS transition incompatibility remains possible; there is no evidence-supported flag fix to apply now.
