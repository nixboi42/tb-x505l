# Why public APIs report zero

For this recorded rate-change stack, the correlated source has a specific return-discard point, not fallback/retry:

```text
update_config: 500 polls with UPDATE set -> -EBUSY
  clk_rcg2_configure -> returns that error
  clk_pixel_set_rate -> returns that error
  clk_change_rate (void): invokes core->ops->set_rate(...)
                         DOES NOT SAVE/CHECK ITS RETURN
                         recalculates software rate; continues children
  clk_core_set_rate_nolock: existing ret remains0 -> return0
  clk_set_rate ->0
```

Byte path: `_opp_config_clk_single` sees clk_set_rate0, stores the requested rounded frequency in `current_rate_single_clk`, returns0; `_set_opp` updates current_opp/enabled and returns0; dev_pm_opp_set_rate0 reaches MSM. Pixel path: direct clk_set_rate0 reaches MSM. `dsi_link_clk_set_rate_6g` checks both **public** results, returns0, and `stage=xfer_rate ret=0` logs this aggregate. No individual provider-success measurement is in that trace. Both warnings are within that same helper and operation window, not unrelated work.

`clk_change_rate` also discards set_rate_and_parent/set_parent callback returns on its rate-driven path. This does not mean every CCF path discards every error: direct parent changes, determine/validation, protection, runtime PM, PRE_RATE_CHANGE notifier veto, normal prepare/enable callbacks can propagate errors. The recorded warnings are in set-rate propagation, not a prepare failure. `stage=xfer_enable ret=0` separately means prepare-enable aggregate returned0; nested references can avoid calling low-level enable/PLL prepare at all.

`clk_disable_unprepare`, clk_disable/unprepare, and pm_runtime_put interface used here have no meaningful provider failure return for MSM to log. Record invocation, refcounts and actual provider callback events instead of inventing rc=0. `dev_pm_opp_set_rate(0)` does return an int, but the deployed 6G disable helper ignores it (confirmed in disassembly). This is a second observability gap.

Reported `clk_get_rate` values are CCF/provider bookkeeping/recalculation. RCG recalc uses programmed CFG/MND plus parent rate, not physical waveform or update acknowledgment. Custom PLL recalc returns cached vco_rate when nonzero; set_rate records it after register writes and does not validate a new lock. Thus a displayed71.4/53.55MHz pair is compatible with a failed RCG handshake or disturbed PLL.

Evidence strength: module-side calls and checks confirmed against exact deployed MSM disassembly; stock-side discard semantics are explicit in RELATED_SOURCE CCF and supported by live stacks/public0. Obtain live provider return via targeted kretprobe next time to close the remaining exact-live-code gap. Function graph alone cannot capture returns on this live config because FUNCTION_GRAPH_RETVAL is disabled.

Returning a hard failure from the consumer would stop before DMA, useful for safety but not by itself repair RCG acknowledgment. Correcting generic CCF return propagation is not a small MSM-only patch: void tree traversal, notifications, sibling partial updates and unwind policy require broader review. No such patch produced here.
