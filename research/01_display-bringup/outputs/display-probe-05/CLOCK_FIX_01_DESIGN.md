# Clock experiment 01 design

Decision: retain the DSI OPP vote between TB-X505X command transfers. This is one temporary behavioral experiment relative to the accepted Probe-04 source.

## Actual source path

`drivers/gpu/drm/msm/dsi/dsi_manager.c:495` `msm_dsi_manager_cmd_xfer()` calls host prepare, command TX/RX, then `msm_dsi_host_xfer_restore()` for each message. Restore disables the command IRQ mask, restores the DSI control register and TX power mode, then calls the configured `link_clk_disable` callback.

The 6G callback `dsi_link_clk_disable_6g()` in `drivers/gpu/drm/msm/dsi/dsi_host.c` calls `dev_pm_opp_set_rate(dev, 0)` before releasing the per-transfer escape/pixel/byte-interface/byte references. `drivers/opp/core.c:1264` `_disable_opp_table()` drops OPP properties/required performance votes and sets `opp_table->enabled=false`. It does not directly set a zero clock frequency. Runtime PM is released separately after the callback.

The next prepare calls `dsi_link_clk_set_rate_6g()`: byte OPP rate request first, explicit pixel rate next. `dev_pm_opp_set_rate()` computes `forced` using its stored single-clock rate. `_set_opp()` can return early for the same OPP only if the table is enabled. Clearing enabled during restore removes that early return, forcing the next byte request through the measured 35.7 MHz / 1.1424 GHz intermediate state before pixel restoration. Probe-04 observed precisely this provider path and stuck pixel update.

## Smallest intervention

Split the existing 6G disable implementation into an internal helper with a `retain_opp` argument, plus the unchanged public callback that passes false. In `msm_dsi_host_xfer_restore()` alone, use the helper with true when the machine is `lenovo,tbx505x`, host ID is 0, host is powered, and the selected callback is the 6G disable function. All four clock-reference releases still execute in their original order. Runtime PM and all prepare/rate/enable calls remain unchanged.

This deliberately tests vote retention rather than adding a rate bypass: the next OPP API invocation remains present and is expected to take its same-enabled-OPP early return. Initial host power-on establishes the already observed working full-rate state. No nominal/effective rate comparison or rounding correction is added.

## Ownership and cleanup

The powered host already owns one baseline set of enabled clock references and a runtime-PM reference. Each command still obtains and releases its own nested references. Retaining the OPP vote adds no clock, regulator, or PM reference. Normal host power-off still calls the public disable callback, which passes false and drops the OPP vote before releasing baseline clock references. Power-on error cleanup also retains its existing OPP drop. Other machines/hosts retain the original callback path.

## Observations

Keep the Probe-04 provider and first-two-packet tracing unchanged. Add a compact `opp_drop_retained` snapshot and one `packet_result` line per packet for the first 256 transfers (and failures afterward), so natural continuation through the 209-command panel sequence can be counted. This is bounded process-context reporting; no additional IRQ or provider prints are introduced.

Static expected result: full rates retained, pixel UPDATE clear, no pixel provider `-EBUSY`, packet 2 DMA DONE. Higher active-host power use is accepted. The experiment does not establish a final power-management architecture.
