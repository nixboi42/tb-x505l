# Decode of DLN0_PHY_ERR = 0x88888

Exact inspected definition: `source-snapshot/drivers/gpu/drm/msm/registers/display/dsi.xml`, DLN0_PHY_ERR relative0xb0. DSI6G register shift4 gives controller address0x01a940b4. This is the controller's **lane-0 error register**, not PHY STAT0 and not five lane-status nibbles.

| Group | Defined single-bit error | Defined bit value | Actual set bit in88888 | Meaning of actual bit |
| --- | --- | --- | --- | --- |
| Escape | DLN0_ERR_ESC bit0 | 0 | bit3 | Unassigned in inspected definition |
| Sync escape | DLN0_ERR_SYNC_ESC bit4 | 0 | bit7 | Unassigned |
| Control | DLN0_ERR_CONTROL bit8 | 0 | bit11 | Unassigned |
| Contention LP0 | DLN0_ERR_CONTENTION_LP0 bit12 | 0 | bit15 | Unassigned |
| Contention LP1 | DLN0_ERR_CONTENTION_LP1 bit16 | 0 | bit19 | Unassigned |

All other bits are0. `0x88888 & 0x11111 == 0`. The definition has five single-bit lane0 errors; it does not define bit3 etc as lane3 errors. That interpretation would invent a four-lane bitmap that this definition does not provide.

Local `dsi_dln0_phy_err` checks the five named bits and writes read status back only when one is set. That is software evidence of write-to-clear treatment for named errors; no per-bit hardware manual proving sticky/reset semantics for the unknown bits is in the evidence. Related [Qualcomm MDSS source](https://android.googlesource.com/kernel/msm/+/android-7.1.0_r0.2/drivers/video/msm/mdss/mdss_dsi_host.c) uses the same11111 mask and conditional status writeback. It does not define the meaning of bits3/7/11/15/19 either.

Value88888 appears at packet1 pre/post-kick, packet2 pre/post-kick and timeout. It therefore predates the failure and coexists with successful DMA/IRQ. It is **not evidence of a newly raised named PHY fault**. Cannot label it expected, benign reset default, sticky lane error, or confirmed reserved-bit readback without a precise hardware definition. Additional PHY/lane-status snapshots remain needed because zero named error bits do not rule out a PLL/lane-state fault.

No error clear, PHY write, or analog constant change was performed. Next instrumentation should preserve raw value plus named-mask result, without clearing unknown bits or treating them as an error trigger.
