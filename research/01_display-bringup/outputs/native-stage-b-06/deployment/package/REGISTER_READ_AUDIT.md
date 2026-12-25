# Probe-07 register-read semantics review

Additional documented 12nm reads: PHY_SYS_CTRL=0x3f0 and HSTX_DRIV_INDATA_CTRL for clock/lane0/lane1/lane2/lane3 at0x0c0/0x100/0x140/0x200/0x240. The accepted custom PHY defines and writes these driver controls; bits2/3 are toggled together by dsi_12nm_hstx_ctrl(). They are configuration readbacks, not proof of live serialized traffic or undocumented HS-active status. No clear-on-read/data-port behavior is implied. Per-lane readbacks are preserved rather than treating lane_status1f1f as sufficient. Existing underrun_cnt is read atomically without changing it.

REGISTERS_REVIEW_PASS. Accepted Probe-06 source/register definitions control this review. No data FIFO port, test generator, reset, W1C-clear register write, unverified scratch range, or guessed packet-counter register is added. All new operations are reads of config/status registers normally inspected/written by the existing drivers. There is no evidence of clear-on-read semantics for any selected register; FIFO/TIMEOUT events are explicitly write-back-cleared by the original error handlers, not by these reads.

DSI offsets below are relative to the already shifted `ctrl_base` accessor. On this 6G controller physical resource base0x1a94000 has another+4 relative to the listed offsets; no second manual adjustment is applied. `dsi.xml` and generated dsi.xml.h establish offsets/fields. Supplemental Qualcomm timeout-status mapping is linked in dsi-video-investigation-01/STATUS_DECODE; it is not exact stock-source identity.

| Register group | Local offsets | Meaning / read semantics |
|---|---|---|
| CTRL, STATUS0 | 0,4 | Host/lane/video enable; live busy/operating status; normal reads, not event clear |
| FIFO_STATUS | 8 | Separate LP/HS-lane empty/full indicators and sticky error events; does not expose FIFO payload; W1C errors |
| VID_CFG0/1 | c,1c | Video format/traffic/power-stop and RGB order configuration |
| ACK_ERR_STATUS | 64 | Latched error status, original driver clears by write-back plus0; not receive-data FIFO |
| LANE_STATUS/CTRL/SWAP | a4,a8,ac | STOPSTATE0..4, ULPS_ACTIVE_NOT8..12, direction16; force/request controls and lane map; config/status reads |
| DLN0_PHY_ERR | b0 | Latched PHY error flags0/4/8/12/16; 0x88888 is not silently reinterpreted as those defined bits |
| LP_TIMER_CTRL | b4 | LP_RX_TO0..15/BTA_TO16..31 configuration; actual durations unknown unless unit encoding established |
| HS_TIMER_CTRL | b8 | HS_TX_TO0..15/resolution16..19/stop enable28 configuration, not a current countdown port |
| TIMEOUT_STATUS | bc | Sticky timeout events: HS TX0, LP RX4, BTA8; original write-back clear remains unchanged |
| CLKOUT_TIMING / EOT | c0,c8 | Clock pre/post timing and TX EoT append configuration |
| ERR_INT_MASK0 / INTR_CTRL | 108,10c | Error-mask config and combined status/enables; observational read does not clear/enable IRQ |
| CLK_STATUS | 11c | Named active clocks and PLL-unlocked status; not a direct HS serializer-progress counter |

12nm PHY offsets relative to existing PHY mapping: PLL_STAT0=3e0 (lockbit1), loop0=60, loop1=2e8, VCO_CTRL=48, PLL_CTRL=3f8, pixel divider SSC9=3b8, SSC0=394. These are defined/used for ordinary PLL config/readback in accepted dsi_phy_12nm.c and previous tracing, not analog programming writes or FIFO data. GCC pixel CMD/CFG=4d000/4d004, byte CMD/CFG=4d044/4d048 relative to existing full diagnostic alias; existing Probe-04 trace and gcc-msm8953.c establish them. No new mapping or clock parent changes.

MDP uses actual acquired INTF/CTL register maps: timing0, config4, frameac, lineb0; CTL_TOP14, CTL_FLUSH18. TOP interrupt raw14 and enables10 are normal status/config reads (the original IRQ handler W1C write is not changed). At first fault only, catalog-selected DMA0 SSPP reads source-size0,address14,stride24,format30. Catalog/SSPP source definitions prove these addresses, rather than assuming a modern DPU block layout. No memory-fetch status is inferred from programmable-prefetch zero.

No documented uncompressed video packet/WC/serializer-progress counter is exposed by the accepted local register model. VIDEO_BUSY/VIDEO_DONE/HS-lane flags cannot resolve accepting/constructing/transmitting/waiting sub-states. Probe-07 explicitly logs `packetizer_counters=NOT_EXPOSED`; no unsupported MMIO is substituted. Lane STOP/ULPS/direction and known PHY-error fields are decoded only as defined, not as a per-lane HS-active monitor.
