# Secondary charger electrical role and aggregate current

Neither candidate SMB1355 has a physically established VIN, BAT/VOUT destination, current-sense network, enable line or control-bus connection on this unit. Roles therefore remain UNKNOWN: parallel battery charger, secondary-input/pogo charger, auxiliary path, monitor or DNP cannot be selected from a driver's name.

The prior qcom,parallel-mode=1 / USBIN_USBIN software label does not supply the missing nets. It does not prove both candidate devices share USB VBUS, that their battery outputs join, or that the deployed board contains either device.

**Critical answer:** PMI632 FCC = 2 A with a secondary enabled does **not establish** total battery charging current <=2 A. There is no validated ownership formula for this PCB. The prior audit's unbounded split percentage and independent peer enable remain open software counterexamples; a future schematic cannot repair those guards by itself.

Conditional accounting requirements, not board findings:

- If independent charger outputs join BAT+, the bound must include each physical battery-current contribution (with system-load/sign conventions and measurement tolerance defined).
- If a secondary stage feeds the primary input in a stack, adding nominal stage current settings would double-count or mix current domains. Trace energy flow before choosing a formula.
- If pogo feeds an independent battery branch, primary USB ICL/FCC may not constrain that branch.

These mutually different possibilities explain why a 2 A master setting cannot be promoted to a total-system safety contract. The authoritative contract must name the enforced current domain, contributing blocks and the sequence that inhibits all paths before ownership transfer.
