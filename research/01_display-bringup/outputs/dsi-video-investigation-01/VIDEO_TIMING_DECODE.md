# Live video timing is internally correct

Accepted source anchors: `dsi_host.c:dsi_timing_setup()` and `dsi_ctrl_enable()`, local `dsi.xml`; compare Probe-06 atomic mode and dsi_video traces, not a generic panel mode.

| Captured value | Decode |
|---|---|
| VID_CFG0 0x9230 | VC0, destination RGB888=3, traffic BURST=2, BLLP_POWER_STOP=1, EOF_BLLP_POWER_STOP=1; horizontal power-stop and pulse-HSA-HE bits clear |
| VID_CFG1 0 | RGB_SWAP=0 (RGB), selector bits clear, as programmed for normal RGB |
| ACTIVE_H 0x35a003a | Start58, exclusive end858; width800 |
| ACTIVE_V 0x5100010 | Start16, exclusive end1296; height1280 |
| TOTAL 0x5230387 | Encoded903/1315, totals904/1316 (driver writes total minus1) |
| ACTIVE_HSYNC 0x000c0000 | Start0, end12; HSA12 |
| ACTIVE_VSYNC_HPOS 0 | No horizontal displacement of vertical sync |
| ACTIVE_VSYNC_VPOS 0x00020000 | Start0, end2; VSA2 |

HBP=58-12=46; HFP=904-858=46. VBP=16-2=14; VFP=1316-1296=20. These are exactly DRM HSA=858-846=12, HBP=904-858=46, HFP=846-800=46; VSA=1302-1300=2, VBP=1316-1302=14, VFP=1300-1280=20. Different origins are deliberate: DRM starts at active display; DSI uses sync-origin coordinates. No off-by-one discrepancy.

MDP INTF values independently agree: HSYNC0x388000c is904/12, VPERIOD0x122720=904*1316, VPULSE0x710=904*2, VSTART0x3880=904*16, VEND0x11e07f=904*1296-1. HCTL0x359003a uses start58/inclusive end857. DSI exclusive858 versus MDP inclusive857 is correct, not a one-pixel mismatch.

Nominal mode clock71.379MHz gives59.999294Hz; programmed PLL/divider model gives71.4MHz and60.016946Hz, before any common spread-spectrum modulation. Geometry/register correctness is HIGH confidence. **Correct conversion of the current mode is not independent proof that these porches, flags or electrical timing are the stock panel's required values.**

Packet payload implied by width/RGB888 is2400bytes. The captured timing registers do not encode explicit uncompressed word counts, null size, chunk count, or the hardware burst scheduling window. Those limits are addressed in PACKETIZATION and BANDWIDTH_ANALYSIS.
