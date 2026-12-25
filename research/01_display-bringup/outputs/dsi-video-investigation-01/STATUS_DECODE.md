# Probe-06 status decode

Exact accepted source: `/home/user/tbx505x/session-2026-09-27/scanout-build-06/source`. Local `drivers/gpu/drm/msm/registers/display/dsi.xml` defines STATUS0 and FIFO_STATUS. Do not substitute another controller's bit layout. This 6G instance has a +4-byte register-base adjustment: local offsets STATUS0=0x004, FIFO=0x008, TIMEOUT=0x0bc correspond to physical 0x1a94008, 0x1a9400c, 0x1a940c0.

## Every set bit

| Register / bit | Local symbolic name | At enable | By frame 2 | Interpretation |
|---|---|---:|---:|---|
| STATUS0 / 3 | VIDEO_MODE_ENGINE_BUSY | 0 | 1 | Video engine busy, not an error or proof of pixels reaching the glass |
| FIFO / 12 | DLN0_LP_FIFO_EMPTY | 1 | 1 | Lane-0 low-power transmit FIFO empty |
| FIFO / 16 | DLN0_HS_FIFO_EMPTY | 1 | 1 | Lane-0 HS FIFO empty indication |
| FIFO / 18 | DLN0_HS_FIFO_OVERFLOW | 0 | 1 | Lane-0 HS overflow event |
| FIFO / 20 | DLN1_HS_FIFO_EMPTY | 1 | 1 | Lane-1 HS FIFO empty indication |
| FIFO / 22 | DLN1_HS_FIFO_OVERFLOW | 0 | 1 | Lane-1 HS overflow event |
| FIFO / 24 | DLN2_HS_FIFO_EMPTY | 1 | 1 | Lane-2 HS FIFO empty indication |
| FIFO / 26 | DLN2_HS_FIFO_OVERFLOW | 0 | 1 | Lane-2 HS overflow event |
| FIFO / 28 | DLN3_HS_FIFO_EMPTY | 1 | 1 | Lane-3 HS FIFO empty indication |
| FIFO / 30 | DLN3_HS_FIFO_OVERFLOW | 0 | 1 | Lane-3 HS overflow event |

Thus 0x11111000 is LP lane0 empty plus four HS-empty indications. 0x55551000 adds exactly 0x44440000: all four HS-lane overflow flags. No FULL, lane HS UNDERFLOW, VIDEO_MDP_FIFO_OVERFLOW bit0, VIDEO_MDP_FIFO_UNDERFLOW bit3, or command-MDP underflow bit7 is set.

STATUS0 busy is a live operating indication; there is no software clear required for ordinary busy. FIFO error flags are latched events cleared by writing their bits back: local `dsi_fifo_status()` performs that write. Qualcomm explicitly describes overflow/underflow errors as sticky in its [error-mask handling](https://android.googlesource.com/kernel/msm.git/+/51cfd1adbc3cdaab6c4cbfc32b675a5322f0bd57%5E2..51cfd1adbc3cdaab6c4cbfc32b675a5322f0bd57/). **Local XML does not specify whether EMPTY/FULL are live levels or additionally latched indications.** Do not infer instantaneous occupancy, FIFO depth, or simultaneous empty-and-full corruption from this snapshot. Reading is not the driver's clear mechanism.

Neither busy nor EMPTY is fatal. Overflow is an error observation, but the exact hardware consequence is not documented here. Local error work only resets for command-MDP underflow, not these lane overflow bits. No panic, IRQ error handling, or automatic recovery is proved by the samples.

## Timeout and interrupt distinction

TIMEOUT bit0 maps to `DSI_HS_TX_TIMEOUT`; bit4 is LP RX and bit8 BTA in Qualcomm's [controller error decoder and clear routine](https://android.googlesource.com/kernel/msm/%2B/a963750b83c50c1eafc89dc233c58abdd194d404%5E2..a963750b83c50c1eafc89dc233c58abdd194d404/). Its physical STATUS/FIFO/timing offsets agree with this +4-adjusted local layout. This mapping supplements an unnamed local TIMEOUT register; it is not an exact TB-X505X vendor-source identity claim. The timeout flag is write-back-cleared locally, not cleared by observational reads.

INTR 0xa220aa00 -> 0xa221aa00 adds VIDEO_DONE bit16 only. ERROR bit24 is not set; VIDEO_DONE mask/enable bit17 is not set. VIDEO_DONE is a hardware frame/completion indication, not evidence of successful panel scanout or an observed video-done ISR. Local ERR_INT_MASK0 is programmed 0x13ff3fe0 (ack-focused). Its HS-timeout mask bit6 and lane-overflow mask bits16..19 are set under the supplementary Qualcomm error-mask mapping, so these raw latches can persist without an ERROR IRQ. Capture actual mask readback next time; no mask change is proposed.
