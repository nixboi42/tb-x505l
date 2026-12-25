# Exact RCG failure and limits

Both first warnings name **pclk0_clk_src**, not byte0_clk_src. Stack: `update_config -> clk_rcg2_configure -> clk_pixel_set_rate -> clk_change_rate`. This identifies the pixel RCG provider. First is invoked during byte OPP programming through shared-parent propagation; second from direct pixel programming. See raw lines514/576 and stacks in `packet1-packet2-events.json`.

## Registers and topology

Reviewed DTB decompiled locally: GCC compatible qcom,gcc-sdm439, base0x01800000, size0x80000. Related provider file gcc-msm8917.c defines the following. Absolute addresses are **source/DT-correlated, not captured register contents**.

| Register | GCC offset | Physical address |
| --- | --- | --- |
| Pixel CMD_RCGR | 4d000 | 0184d000 |
| Pixel CFG_RCGR | 4d004 | 0184d004 |
| Pixel M / N / D | 4d008 / c / 10 | 0184d008 / c / 10 |
| Byte CMD / CFG | 4d044 / 4d048 | 0184d044 / 0184d048 |
| Pixel branch CBCR | 4d084 | 0184d084 |
| Byte / escape branch CBCR | 4d094 / 4d098 | 0184d094 / 0184d098 |

CMD: UPDATE bit0, ROOT_EN bit1, DIRTY_CFG/N/M/D bits4/5/6/7, ROOT_OFF bit31. CFG: HID bits4:0 for this provider (hid_width5), source selector bits10:8, M/N mode bits13:12 (dual-edge encoding2), HW_CLK_CTRL bit20. M/N/D have width8 and encoded complemented N/D; preserve raw fields and decode via provider equations, not simple raw N division. HID division is (HID+1)/2 when nonzero; 1 gives /1, 2 gives /1.5. Pixel ratio candidates: 3/8,2/9,4/9,1/1,2/3,16/35,4/15, with parent match tolerance100kHz.

Pixel source map: selector0 XO,1 DSI0PLL pixel output,3 DSI1PLL. Expected selector1 from reviewed assigned-parent DT. Actual selector unknown. Consumer chain: DSI0 `pixel` → gcc_mdss_pclk0_clk → pclk0_clk_src → dsi0pll (VCO/24). DSI0 `byte` → gcc_mdss_byte0_clk → byte0_clk_src → dsi0pllbyte (VCO/32). Both fixed-factor outputs propagate rates to one custom 12nm VCO. Consumer-level trace `parent=71400000` reads the branch parent rate, not the raw RCG selector or physical parent waveform.

## What update_config proves

It sets UPDATE through regmap_update_bits, then reads CMD up to500 times with1us delays. Clear UPDATE means acknowledgment and return0. A regmap access error returns before this warning. The recorded warning means all500 sampled CMD values had UPDATE set; next return is -EBUSY in correlated source. The named warning and stack pinpoint this poll, not a generic clk_set_rate rate-protection error.

Not established: CMD value before the update, whether a physical write occurred, ROOT_OFF, branch halt state, exact latch/ack mechanism, or source selector. If UPDATE was already1, a conventional read/modify/write update_bits can skip a same-value write; the prior request might still be pending. Need before/after values and actual write/changed indication. There is no captured evidence choosing among pre-existing stuck request, new non-acknowledged request, insufficient clock/root/power state, retuning a running PLL, or handshake conflict. Second warning may encounter the first stuck UPDATE, but that is a hypothesis.

Do not claim a 500us wall-clock duration: software delays/read overhead/WARN printing intervene. Do not force-write/clear UPDATE, add delay, set ROOT_EN, or change source as analysis.

Branch CBCR enable is bit0; OFF bit31 and NOC FSM bits30:28 are used by branch2 halt checks. Enabled=1 alone does not prove an active branch. DSI command-clock activity bits are downstream, not substitutes for CBCR. Later power-off reports pclk branch stuck-on; it is a separate later failure and not proof branches gated between packets1/2.

Source anchors: clk-rcg2.c update_config115, configure around580, byte2 determine around1044, pixel determine/set around1124/1148; gcc-msm8917.c pclk0 around1188, byte0 around605, branches2802–2935. These sources remain RELATED_SOURCE to the live built-ins.
