# MSM DSI command-DMA semantic audit

Source basis: `display-clang22-src` at HEAD `57ea9b9` plus recorded dirty PHY/panel/DT changes; the DSI host file itself is not modified in that worktree. These conclusions are static. The historical `-110` log is secondary evidence; raw tablet register captures are absent.

## Call graph and packet path

`inx_ili9881c_800p_on()` (`panel...c:52-270`) → its `mipi_dsi_dcs_write_seq` macro (`:17-25`) → `mipi_dsi_dcs_write_buffer()` (`drm_mipi_dsi.c:920-948`) → `mipi_dsi_device_transfer()` → `dsi_host_transfer()` (`dsi_host.c:1766-1780`) → `msm_dsi_manager_cmd_xfer()` (`dsi_manager.c:495-539`) → `msm_dsi_host_xfer_prepare()` (`dsi_host.c:2158-2191`) → `dsi_cmds2buf_tx()` (`:1522-1562`) → `dsi_cmd_dma_add()` (`:1322-1372`) → `mipi_dsi_create_packet()` (`drm_mipi_dsi.c:541-584`) → `dsi_cmd_dma_tx()` (`dsi_host.c:1439-1470`) → `msm_dsi_manager_cmd_xfer_trigger()` (`dsi_manager.c:541-557`) → `msm_dsi_host_cmd_xfer_commit()` (`dsi_host.c:2357-2370`). Restore occurs after the transfer (`dsi_manager.c:526-537`).

The first stock-matching `ff 98 81 03` is 4 transmitted bytes, DCS long type `0x39`, and becomes an 8-byte padded MSM DMA descriptor. The second `01 00` is 2 transmitted bytes, DCS short-with-parameter type `0x15`, and becomes a 4-byte MSM descriptor. Both use the same manager, DMA trigger and completion wait; `dsi_cmd_dma_add()` sets descriptor bit 6 for long packets only. A packet-format-specific controller issue remains possible, but the C code has no separate type-0x15 DMA path. `data0=0x1,len=4` in the historical log is consistent with packet 2; the log's ordinal is conflicted and unproven without raw captures.

## Registers and completion

The local generated register description (`registers/display/dsi.xml`) defines `DMA_BASE` at 0x44, `DMA_LEN` at 0x48, `TRIG_DMA` at 0x8c, and `INTR_CTRL` at 0x10c. `DSI_IRQ_CMD_DMA_DONE` is bit 0; its mask is bit 1. `dsi_host.c:2357-2370` writes DMA base, length and trigger, then `wmb()`. The host uses a 32-bit DMA-base register, with a `uint64_t` IOVA narrowed via `dsi_manager.c:541`; whether the returned IOVA is safely below 4 GiB requires a live value. A first successful transfer using the same buffer would weaken this as an explanation for a second-only stall.

`msm_dsi_host_xfer_prepare()` enables the CMD_DMA_DONE mask after OR-ing `DSI_CTRL_CMD_MODE_EN|DSI_CTRL_ENABLE` into control. `dsi_cmd_dma_tx()` calls `reinit_completion()` immediately before triggering and waits 200 ms. The IRQ handler (`dsi_host.c:1681-1707`) reads `INTR_CTRL`, writes that value back to acknowledge status, and completes `dma_comp` when bit 0 is set. `dsi_intr_ctrl()` read-modify-writes the same register under `intr_lock` (`:726-745`). Thus neither missing reinitialization nor an obvious absent interrupt-mask write is supported by source. A live read of status/mask before and after each transaction is needed to decide whether the IRQ was lost, not raised, or raised but not delivered. The W1C semantics must be confirmed on this exact host revision.

Hardware version is read at runtime from `DSI_VERSION`/`DSI_6G_HW_VERSION` (`dsi_host.c:37-82`); `dsi_cfg.c:300-350` selects generation-specific ops. DT's `qcom,mdss-dsi-ctrl` alone does not identify the minor version. The 6G path uses GEM/IOVA DMA and `dsi_link_clk_set_rate_6g`; a different runtime version may select different ops. Capture version registers to settle generation; no local proof of a register-layout mismatch was found. The 6G register shift constant is 4 in `dsi_cfg.h:39`, used during version detection.

## Power and video state

`dsi_host_transfer()` refuses transfers when `power_on` is false. Transfer preparation runtime-resumes the host, sets link clock rates, enables link clocks, and enables command mode. For LP messages the host retains low-power DMA mode; non-LP toggles `CMD_DMA_CTRL_LOW_POWER` around the transfer (`dsi_host.c:1181-1191,2179-2204`). Panel init messages use LPM. `dsi_wait4video_eng_busy()` (`:1215-1240`) waits for video completion only if the video engine is busy and the host is enabled, then delays 2–4 ms. Command DMA is intended to operate before video streaming; its trigger does not require a running video engine. The BLLP length check in `dsi_cmds2buf_tx()` applies to video-mode panels even before streaming; both 4- and 8-byte descriptors fit easily in an 800×RGB888 line.

## Concrete error handling weakness

`msm_dsi_host_xfer_prepare()` at `dsi_host.c:2174-2176` ignores returns from `pm_runtime_get_sync()`, `link_clk_set_rate()` and `link_clk_enable()`, then unconditionally writes controller registers and returns 0. In contrast, power-on at `:2509-2520` checks rate and enable errors. `dsi_link_clk_set_rate_6g()` (`:381-409`) propagates `clk_set_rate(pixel_clk)` failure. The exact historical lowercase `rcg didn't update its configuration` originates at `clk-rcg2.c:114-137` and returns `-EBUSY`; if it occurred in transfer preparation, this error could be ignored and a DMA trigger attempted with a stale/disabled clock. This is a **HIGH-confidence code defect** and a plausible explanation for the sequence first packet completes, second stalls if the clock programming fails between transfers. It is **not** yet a proven cause of the historical timeout: the raw stack/timestamp and live clock-gate/RCG state are missing. Repeated enable/disable at each transfer may also disturb state; source alone does not prove it does.

## First-success/second-timeout hypotheses

| Hypothesis | For | Against / limit | Discriminator | Confidence |
|---|---|---|---|---|
| Clock/RCG update fails on next transfer, ignored by `xfer_prepare` | Reprogramming occurs per command; historical warning; return ignored | Warning call site and timing not captured | rate/enable return, RCG CMD/CFG, clock enable state before each trigger | Medium |
| Short-packet descriptor or command engine state differs after long packet | 0x39 → 0x15, 8 → 4 bytes; bit 6 differs | Both traverse same DMA path; stock uses 0x15 | descriptor bytes, DMA base/len, STATUS0, FIFO/ACK errors per packet | Low–medium |
| IRQ status/mask/ack problem | Missing CMD_DMA_DONE exactly yields 200 ms wait | Source reinitializes completion, enables mask and acknowledges IRQ | INTR_CTRL bit 0/1 before trigger, at timeout; IRQ count/handler entry | Medium |
| PHY or lane clock loses valid state between commands | Clock/PHY are necessary for LP transaction | First success implies initial link worked; PLL lock alone insufficient | PLL lock, lane stop/ULPS/CLK status before each trigger | Low–medium |
| Panel refuses vendor register 0x01 | Packet 2 reaches different panel command | CMD_DMA_DONE is controller-local; packet is stock exact | Distinguish DMA_DONE from ACK/PHY error; only pursue if controller completed | Low |

No source-supported basis exists to call the panel's `01 00` packet malformed. No static evidence shows that a reset, missing memory barrier, or uninitialized completion must be added between packets. The next probe should capture small before/after register snapshots and clock return codes, not blindly alter packet bytes.
