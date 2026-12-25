# Ranked findings and hypotheses

Severity reflects static evidence and likely impact; causal rankings below are hypotheses, not verdicts. No CRITICAL issue is proven. There are **2 HIGH**, **2 MEDIUM**, and several INFO observations.

## HIGH-1: custom 12 nm PHY ignores declared vcca rail (confidence HIGH)

- **Source:** `drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c:612-640`, config lacks `.regulator_data/.num_regulators`; `dsi_phy.c:679-686,746-754` gets/enables exactly `num_regulators`; reviewed DTB `phy@1a94400` has `vcca-supply=<PM8953 L3>`; board DTS `sdm429-lenovo-tbx505x.dts:237-244` does not mark L3 always-on/boot-on.
- **Observed static behavior:** PHY gets/enables zero regulators. A required L3 rail, if not held by another consumer, may be off or drift through boot/probe. **Likely symptom:** PLL/lanes fail or become intermittent, potentially no command completion; historical lock means it was powered at least temporarily.
- **Fix concept:** add `vcca` regulator entry to 12 nm PHY config and retain generic enable/disable unwind. **Verify:** regulator summary/voltage before and after PHY enable, then lock/lane status and packet outcomes. A narrow unapplied patch is justified after audit.

## HIGH-2: DSI transfer preparation discards clock/PM errors (confidence HIGH)

- **Source:** `dsi_host.c:2174-2176` ignores `pm_runtime_get_sync`, `link_clk_set_rate` and `link_clk_enable`; `:381-409` propagates pixel-clock `clk_set_rate` failure; `clk-rcg2.c:114-137` returns `-EBUSY` for the exact historical warning. Initial power-on path `dsi_host.c:2509-2520` checks the same operations.
- **Observed static behavior:** transfer may arm CMD DMA even if runtime resume, pixel/byte rate or clock enable failed. **Likely symptom:** CMD_DMA_DONE timeout, especially if a repeated rate update fails between packet 1 and 2. Historical causal linkage is MEDIUM because raw call stack/registers are absent.
- **Fix concept:** propagate each error and unwind only resources successfully acquired; avoid unbalanced restore. **Verify:** log return codes, RCG CMD/CFG and clocks for packets 1–3. No patch drafted here because exact PM/clock unwind needs dedicated review.

## MEDIUM-1: panel backlight error leaves DSI in HS mode (confidence HIGH)

- **Source:** panel source `:370-400` clears `MIPI_DSI_MODE_LPM`, returns immediately on DCS brightness error, restores LPM only on success. Stock panel describes backlight command state as LP.
- **Likely symptom:** later brightness/retry transfers differ from intended LP behavior; it cannot explain early init packet 2. **Fix concept:** save/restore flags across all returns, verify whether LP should be used for backlight. **Experiment:** capture brightness packet type/flags and state after an injected failure.

## MEDIUM-2: timeout leaves partial display state (confidence MEDIUM)

- **Source:** `dsi_cmd_dma_tx()` times out without engine reset; panel `prepare()` asserts reset but does not power cycle, and `prepared=false` skips off sequence; generic atomic cleanup timing is not preserved in a raw log.
- **Likely symptom:** repeated probes within one boot depend on prior state and produce misleading results. **Fix concept:** recovery sequencing only after specific stuck-state data; operationally cold reboot each trial. **Experiment:** compare DMA/PHY/clock state immediately after timeout with fresh boot.

## INFO observations

- Exact panel init sequence is 209/209 stock type+payload matching; `01 00` is stock vendor-page type 0x15, not a demonstrated software-reset error.
- Reviewed DTB selects MDP5, although historical prose sometimes says DPU. The exact runtime path needs module/DT log confirmation.
- `ubwc_config.ko` is a root-compatible data provider and makes no direct MMIO writes; reviewed MDP5/UBWC1 path skips MDSS UBWC programming.
- DSI completion is controller-local; panel rejection alone is a weak explanation for missing CMD_DMA_DONE. The reported first/second packet ordinal is conflicted in secondary sources.

## Current timeout hypotheses, ranked

1. **Clock/RCG failure during repeated command preparation, ignored by caller** — support: exact RCG warning, repeated rate calls, ignored return; against: no raw timing or gate state. Confidence MEDIUM. Observe rate/enable returns, GCC CMD/CFG, DSI CLK_STATUS per packet.
2. **Command DMA completion/status/IRQ lifecycle or short-descriptor state** — support: 200 ms wait specifically on CMD_DMA_DONE and 0x39→0x15/8→4 descriptor change; against: code reinitializes completion, enables mask and uses same DMA path. Confidence LOW–MEDIUM. Observe descriptor and INTR_CTRL bit0/bit1, IRQ handler, STATUS0/FIFO before and after each transfer.
3. **12 nm PHY supply or lane state** — support: vcca rail is never voted by custom config, analog constants lack independent source; against: first historical transfer and PLL lock suggest initial link functioned. Confidence LOW–MEDIUM for historical timeout, HIGH for rail-management defect. Observe PM8953 L3 voltage/consumer and PLL/lane status at each packet.

Panel command conversion, UBWC data and raw numeric divider math rank below these because local evidence is contrary or lacks a route to command-DMA completion failure.
