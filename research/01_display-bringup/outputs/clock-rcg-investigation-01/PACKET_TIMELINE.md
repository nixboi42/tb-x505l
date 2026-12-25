# Precise packet timeline

Primary raw source: `../native-stage-b-02/tablet-state/native-stage-b-02/post-msm-plus-3s/dmesg-full.txt`. Line numbers below refer to that immutable file. [Extracted events and warning stacks](packet1-packet2-events.json) retain exact text. Host journal timestamps are receipt times and can lag variably; do not use them to estimate these short hardware intervals. Printed printk seconds and embedded `ktime_get_ns()` are separate clock bases here (about 18.38 ms apart); do not subtract across bases.

| printk seconds | Raw line | Event / exact evidence |
| --- | ---: | --- |
| 787.684776 | 477 | Early PHY PLL prepare: lock ret=0, STAT0=3, VCO=1,003,200,000. This is not the final operating PLL configuration. |
| 787.771687 | 486 | MSM DRM initialized on minor 1. Registration does not establish successful panel prepare. |
| 787.790712 | 497 | VCCA enable ret=0, enabled=1, voltage=1,140,000 uV. |
| 787.790743 | 498 | Analog enable snapshot STAT0=0, CTRL0=1, SYS_CTRL=9. Later lock succeeds; do not mistake this intermediate state for the timeout state. |
| 787.791619 | 499 | Host power-on PM ret=0. Earlier regulator enabling is source-established, without individual timestamps. |
| 787.792144 | 500 | Power rate ret=0; requested pixel 71,379,000, byte 53,534,250; reported 71,400,000 / 53,550,000. |
| 787.792501 | 501 | Operating PLL prepare: lock ret=0, STAT0=3, VCO=1,713,600,000. |
| 787.792526 | 502 | Power link enable ret=0. Timing/reset/control initialization follows in source, without individual traces. |
| 787.807789 | 503 | Packet 1 entry: type39, len4, flags2 (LP), ff 98 81 03. |
| 787.807820 | 504 | Packet 1 PM ret=0. |
| 787.807849 | 505 | Packet 1 rate ret=0, final pixel/byte 71.4/53.55 MHz. No RCG warning during this preparation. |
| 787.807867 | 506 | Packet 1 enable ret=0, esc/byte/pixel enabled=1. |
| 787.807883 | 507 | Packet 1 DMA buffer length8. |
| 787.807904 | 508 | Packet 1 pre-kick: STATUS0=0, CLK_STATUS=67cf, INTR=a220aa02, TRIG=0. |
| 787.807919 | 509 | Packet 1 post-kick: STATUS0=3, CLK_STATUS=77cf, INTR=a220aa03, TRIG=1, FIFO=11110000. DONE already set in this sampled state. |
| 787.807929 | 510 | Packet 1 IRQ raw=a220aa03, DONE=1, mask=1; handler acknowledges and completes dma_comp. |
| Between DONE and packet 2 entry | No trace | Manager waits for completion, performs xfer_restore, then caller starts next transfer. Restore includes IRQ-mask removal, CTRL restore, OPP0, clock reference release, PM put. Exact times/results/physical effects missing. |
| 787.808306 | 511 | Packet 2 entry: type15, len2, flags2, 01 00. No changed panel-command interpretation. |
| 787.808334 | 512 | Packet 2 PM ret=0. |
| 787.809508 | 514–575 | **RCG failure 1**, pclk0_clk_src, update_config. Stack includes `_opp_config_clk_single -> dev_pm_opp_set_rate -> dsi_link_clk_set_rate_6g+0x4c`. This is inside byte OPP rate setting, reaching pixel RCG through shared-parent propagation. |
| 787.812543 | 576–633 | **RCG failure 2**, same pixel RCG. Stack includes `clk_set_rate -> dsi_link_clk_set_rate_6g+0x5c`, without OPP. Explicit pixel-rate operation. |
| 787.813902 | 634 | Packet 2 combined rate trace ret=0, final reported rates again 71.4/53.55 MHz. Both lower failures have already happened. |
| 787.813921 | 635 | Packet 2 enable ret=0, esc/byte/pixel enabled=1. |
| 787.813939 | 636 | Packet 2 DMA buffer length4. |
| 787.813964 | 637 | Packet 2 pre-kick: STATUS0=0, CLK_STATUS=47cf, INTR=a220aa02, TRIG=1. |
| 787.813979 | 638 | Packet 2 post-kick: same STATUS0/clock/INTR/FIFO; no sampled engine busy or DONE. |
| 788.015164 | 640 | Packet 2 software wait timeout: STATUS0=0, INTR=a220aa02, ACK=0, hardware TIMEOUT_STATUS=0, PHYERR=88888. |
| 788.015201 | 641 | Packet timeout trace, same type15/01 00, DMA len4. |
| 788.015918 | 643 | Panel initialize fails -110. |

Ordering is unambiguous: **packet 1 DONE → restore interval → packet 2 PM → byte-OPP pixel-RCG warning → direct pixel-RCG warning → successful-looking API summary → packet 2 kick → no sampled DONE → timeout**.

Embedded-ns deltas: packet 1 pre-kick to IRQ 27,605 ns; IRQ to packet 2 entry 375,264 ns; packet 2 PM to rate summary 5,567,766 ns; pre-kick to timeout 201,196,393 ns. These include tracing/scheduling and are not exact device execution latencies. WARN stack printing perturbs timing. Do not manufacture an OPP-drop timestamp inside the untraced restore interval.

Full continuous evidence has 69 TBX505X_TRACE lines and 28 RCG warnings (14 byte-OPP, 14 direct-pixel). Later transfers include automatic backlight/userspace activity and teardown, not a second manual MSM insertion. At host receipt time 866.622534 a separate `gcc_mdss_pclk0_clk status stuck at 'on'` warning occurs during `msm_dsi_host_power_off`, much later than the first stall. It supports a persisting clock-state problem but cannot explain first-stall ordering by itself.
