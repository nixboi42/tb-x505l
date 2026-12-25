# Clock / PM / OPP callgraph

Source files are immutable copies under `source-snapshot/`. Function names are authoritative anchors; dsi_host.c key anchors: rate404, enable456, disable572, IRQ1720, prepare2216, restore2300, commit2448, power-on2576. Deployed MSM callsite disassembly confirms OPP call at +0x48 (stack return +0x4c), pixel call at +0x58 (return +0x5c), and unchecked OPP0 in disable. CCF/OPP/GCC implementation remains RELATED_SOURCE to live stock; do not claim an instruction-exact live built-in match.

## Power-on ownership

`msm_dsi_host_power_on`: regulator_bulk_enable → pm_runtime_resume_and_get → link_clk_set_rate → link_clk_enable → pinctrl default → timing setup → software reset → control enable → power_on=true.

6G rate: `dev_pm_opp_set_rate(byte request)` → `clk_set_rate(pixel request)` → optional `clk_set_rate(byte_intf request)` if present. DT clock list has no byte_intf clock. Escape clock rate is not separately changed by this 6G rate callback.

6G enable: `clk_prepare_enable(esc)` → byte → pixel → byte_intf (NULL is a no-op). Errors return and unwind successful enables. The normal power-on references stay held until power-off. Runtime resume bulk-enables mdp_core/iface/bus clocks; runtime suspend bulk-disables them. A PM get does not necessarily invoke resume when already active.

## Every transfer: same compiled prepare/restore for packets 1 and 2

```text
dsi_host_transfer (command mutex; seq increment)
  msm_dsi_manager_cmd_xfer (single DSI; write, not read)
    msm_dsi_host_xfer_prepare
      pm_runtime_resume_and_get
      dsi_link_clk_set_rate_6g
        dev_pm_opp_set_rate(dev, byte_requested)
          clk_round_rate(byte) -> fixed factor -> shared VCO determine
          find ceiling OPP; _set_opp
            same enabled OPP / same stored rate? early return
            otherwise required OPP / PM-domain / bandwidth operations
            _opp_config_clk_single -> clk_set_rate(byte, rounded_freq)
              clk_core_set_rate_nolock -> clk_change_rate(top)
                VCO .set_rate; fixed-factor descendants
                sibling pixel RCG .set_rate -> configure -> update_config
        clk_set_rate(pixel, pixel_requested)
          CCF no-op if rounded rate == current software rate
          otherwise shared-VCO / pixel RCG rate propagation
        optional clk_set_rate(byte_intf)
      dsi_link_clk_enable_6g
        prepare/enable esc, byte, pixel, optional byte_intf
      LP both packets: no dsi_set_tx_power_mode(HS) call
      save CTRL; write CTRL with CMD_MODE_EN / ENABLE
      enable CMD_DMA_DONE interrupt mask
    dsi_cmds2buf_tx
      packet builder -> DMA IOVA -> reinit_completion
      wait for video boundary if needed -> commit BASE/LEN/TRIG=1
      wait for DMA completion; success or -110
    msm_dsi_host_xfer_restore (also after transmit failure)
      disable CMD_DMA_DONE mask; restore saved CTRL
      LP both packets: no extra LP mode restore call
      dsi_link_clk_disable_6g
        dev_pm_opp_set_rate(dev, 0) [return ignored]
        clk_disable_unprepare esc, pixel, byte_intf, byte
      pm_runtime_put
```

Bandwidth vote/unvote comments in MSM are TODOs, not operations. OPP core has bandwidth handling, but reviewed DSI OPP nodes have no bandwidth entries. Required-opps/performance votes are different from a measured interconnect bandwidth transition.

## Packet 1 vs packet 2 execution

At the MSM instruction level both LP messages run the same PM/rate/enable/control/mask sequence. Message type only changes later long/short DMA packet formatting (8 vs4 bytes), not clock callback choice. No per-packet `clk_set_parent` in the actual 6G callback. The 6G v2.9 helper changes parents, but that is not the callback in the recorded stacks. Assigned parents are boot DT policy, not observed per-command reparenting. CCF can propagate parent rates and can reparent if determine_rate selects a different parent; selection change is not measured here.

At OPP/CCF level paths are state-dependent, not instruction-identical: packet 1 can take enabled-same-OPP early return, followed by pixel same-effective-rate no-op. Packet 2's byte path demonstrably enters _opp_config_clk_single and provider rate propagation; pixel direct call also enters its provider. Offline model and restore-vote semantics explain this asymmetry without changing the panel command.

Calls occur around **every command**, but provider writes/gating need not occur on every call. With baseline references the ordinary enable_count/prepare_count model is 1→2→1, not 0→1→0. Actual counts were not captured. Never equate `clk_disable_unprepare` invocation with observed branch shutdown. OPP enabled is a boolean vote state, not a nested clock-enable reference count.
