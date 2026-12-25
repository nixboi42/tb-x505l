# DSI host error handling: focused patch 0002

## Call path and reason for the change

Panel DCS write → `dsi_host_transfer()` → `msm_dsi_manager_cmd_xfer()` → `msm_dsi_host_xfer_prepare()` → command buffer/DMA trigger/wait → restore. In `dsi_manager.c:495-539`, a failed prepare is **not** followed by restore for that failed host. Thus prepare itself must release whatever it acquired; a bonded peer that prepared successfully is restored by the manager. Existing `xfer_prepare` returned zero after three unchecked calls and then changed DSI_CTRL/IRQ mask, allowing DMA to run despite clock failure.

| Call | Return and prior handling | Required handling / cleanup | If ignored |
|---|---|---|---|
| `pm_runtime_get_sync` in `xfer_prepare` | `int`; ignored. Failure can leave usage count incremented. Host runtime resume calls `clk_bulk_prepare_enable` and propagates its error. | Use `pm_runtime_resume_and_get`; on negative return, abort with no put. | Bus clocks/MDSS interrupt clock may be off, and later restore can underflow or mask a prior reference. |
| `link_clk_set_rate` in `xfer_prepare` | `int`; ignored. 6G implementation returns OPP/pixel/byte-interface errors, including RCG `-EBUSY`. V2 version also returns set-rate errors. | Return failure before touching DSI_CTRL/IRQ; put only newly acquired host PM reference. Existing bridge-level clocks/OPP may already be on; do not call link disable on an unenabled *new* reference. | DMA runs with unknown byte/pixel state. |
| `link_clk_enable` in `xfer_prepare` | `int`; ignored. 6G and V2 helpers check each `clk_prepare_enable` and unwind their own partial increments. | Return failure and put new PM reference. Do not call link disable again after its self-unwind. | DMA can trigger with escape, byte or pixel clock absent; later restore may disable a reference it did not acquire. |
| `pm_runtime_get_sync` in initial `msm_dsi_host_power_on` | `int`; ignored although subsequent rate/enable returns are checked. | Use `pm_runtime_resume_and_get`; on failure release host regulators and SFPB. On later clock setup failure, drop PM, regulator, SFPB and 6G OPP vote. | Host setup can access unclocked MMIO; failed rate/enable path can leak PM usage/OPP vote. |

`patches/0002` implements those four checks. On successful transfer the original PM get, rate, enable, controller/IRQ mutation, restore, clock disable and PM put ordering is preserved. On initial host power-on, `fail_disable_clk` is reached only after link clocks were successfully enabled; `fail_opp_vote` handles setup failure before a new link-clock reference exists. A failed 6G OPP cleanup is logged while preserving the original setup error. SFPB is turned off for all power-on errors after its enable.

`pm_runtime_resume_and_get()` is available and already used by the local PHY core. Unlike `pm_runtime_get_sync()`, it drops the usage increment automatically when resume fails. This makes an early error return unambiguous. The 6G OPP performance vote is per host device rather than a per-transfer gate count. On a failed command preparation, patch 0002 leaves the current OPP state for host power-off to clear; it cannot safely infer a prior vote from the return alone. On failed *initial* power-on it drops the vote. There is an existing successful-path concern: `dsi_link_clk_disable_6g()` unconditionally calls `dev_pm_opp_set_rate(dev, 0)` during every command restore even though the bridge-level host/link clock reference remains active. The next command re-votes before DMA, but the intervening performance-state drop could matter and should be observed. Patch 0002 intentionally does not change that successful-path policy without runtime evidence.

## Other observed ignored results and scope

- `dsi_get_config()` at probe ignores `pm_runtime_get_sync` before version read. Its API returns a config pointer, so a correct deferred-probe preserving repair would change its return/error plumbing and probe cleanup. This is an adjacent probe-path defect, but is not the HIGH transfer-preparation path and was not changed in this narrow patch. Capture actual DSI version and probe logs before expanding scope.
- `msm_dsi_host_snapshot()` ignores PM get in a debug snapshot helper. It is not used to prepare the packet transfer.
- `dsi_link_clk_set_rate_6g_v2_9()` logs but does not propagate two `clk_set_parent` failures. That op is selected only for 6G v2.9. The reviewed SDM429 config is expected to be earlier 6G, but actual minor version remains a hardware question. If v2.9 is observed, this becomes a separate required parent-change patch with rollback design; the current first test should record host version.
- `msm_dsi_sfpb_config()` is `void` and ignores `regmap_update_bits` failure. The present patch balances the SFPB state on errors but does not redesign that helper.
- `pinctrl_pm_select_sleep_state()` return at power-off is ignored; it is shutdown cleanup, not a route to preparing this DMA transfer.

The patch preserves the 200 ms wait, packet creation, completion reinitialization, and panel bytes. It prevents the particular error-to-DMA transition; it cannot prove the historical timeout was caused by such an error.
