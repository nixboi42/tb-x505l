# PHY power lifecycle and failure unwind

The sequence below follows `dsi_manager.c:139-194,211-270`, `dsi_phy.c:679-712,739-810`, `dsi_host.c:381-472,2378-2388,2480-2575`, and custom `dsi_phy_12nm.c:310-505,585-640` in the reviewed tree.

## Bring-up order

1. **Probe:** map PHY registers, acquire required VCCA by devm bulk get, enable PHY runtime PM/iface clock management, register 12 nm PLL clocks. Regulator acquisition is a handle, not an enable vote.
2. **Bridge power-on:** manager pulses host `REG_DSI_PHY_RESET` before PHY generic enable. This pre-vote reset is existing shared behavior, not a new property of patch 0001.
3. **PHY generic enable:** runtime resume obtains the PHY PM/iface reference, then bulk enables VCCA. The 12 nm `.enable` writes analog/lane timing registers only after that success. Its PLL restore hook is absent, so restore is a no-op for this config.
4. **Host power-on:** host SFPB and host regulators, host runtime PM/bus clocks, then `link_clk_set_rate`. On 6G this requests byte OPP and sets pixel/byte-interface rates. CCF may call 12 nm VCO `.set_rate`, programming PLL registers while VCCA is on.
5. **Clock enable:** `link_clk_enable_6g` prepares/enables escape, byte, pixel, byte-interface clocks. VCO `.prepare` drives SYS_CTRL and checks `DSIPHY_STAT0` lock bit 1, then VCO `.enable` turns on GP clock and HS TX drive. Host pinctrl/timing/controller and IRQ become active; panel commands run while bridge remains powered.
6. **Shutdown:** manager disables IRQ, host controller/link clocks and host PM/regulators/SFPB, then PHY custom disable, VCCA bulk disable, PHY PM put. CCF clock disable/unprepare releases PLL and HS TX before VCCA drops in the normal path.

## Failure points

| Failure | Required unwind |
|---|---|
| PHY runtime resume | Return error; `pm_runtime_resume_and_get` leaves no PM usage reference on failure. No rail vote exists. |
| VCCA bulk enable | Bulk helper undoes partial votes; generic PHY code puts its PM reference. No analog write. |
| Custom PHY enable | Generic core bulk disables VCCA and puts PM. Current custom function cannot fail after writing; any future failure after partial MMIO programming should also disable its hardware before returning. |
| PLL restore | Generic core invokes custom disable, bulk disables VCCA and puts PM. Currently no 12 nm restore callback, so this branch cannot fail for this PHY. |
| Host PM/rate/link/pinctrl | Patched host unwinds its acquired resources, returns error; manager calls `dsi_mgr_phy_disable()` and drops VCCA. On rate/enable failure before active link clocks, patch 0002 drops the 6G OPP vote without calling `link_clk_disable` on unprepared clocks. |
| PLL lock | VCO `.prepare` returns error; CCF and `link_clk_enable_6g` unwind partial clocks; host error path drops OPP/PM/regulators; manager disables PHY/VCCA. |
| Command prep | Patched transfer prep returns error before controller register writes; manager restores only any *other* successfully prepared bonded host. The failed host itself balances its new PM reference; no new link-clock enable is left. Existing bridge-level PHY VCCA vote remains until bridge power-off. |

A regulator `is_enabled` result or PLL lock bit alone does not prove voltage margin or lane signal integrity. The next hardware trace must correlate the rail, PLL and DSI clock/status state around the first transfers.

**Repeated calls:** the normal bridge state machine pairs power-on with power-off. The local nonbonded manager and generic PHY core do not enforce idempotence internally, so an unexpected duplicate enable/disable could skew regulator/PM counts; the trace should reveal repeated `vcca_enable` for a single bridge-on interval. This is not a reason to alter the narrow VCCA config patch without evidence of duplicate callbacks.
