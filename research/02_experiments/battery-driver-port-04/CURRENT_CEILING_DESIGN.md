# Charger-local hard-ceiling design (not integrated)

Immutable TB-X505X limits: USB ICL<=2,000,000 uA, total charging FCC<=2,000,000 uA, FV<=4,400,000 uV. These are port ceilings, not PMI632 absolute ratings. No DT/profile/runtime command may raise them. An exact stock change would require a separate reviewed contract, not a runtime override. Valid lower parsed/profile/JEITA limits remain lower.

Choose one device-local policy/guard boundary within the SMB5 library and its main setters, without generic power_supply/DRM/regmap ABI changes. The least invasive safe design is layered because no single donor layer covers every path:

| Layer | Required behavior | Why it alone is insufficient |
|---|---|---|
| initialization/parse | remove3 A board fallback; zero/unready means inhibited; identify subtype first, validate DT/profile, then assign min(parsed,board) | callbacks and direct main setters can bypass an initializer |
| descriptors | private PMI632 FCC/USB max2 A and FV max4.4 V (lower validated caps take precedence) | INT_MAX skips descriptor programming; raw writes bypass descriptors |
| permanent votes | fixed hardware/platform ceiling clients in USB_ICL/FCC/FV; never withdraw them on disconnect/thermal/profile work | direct setters and peer properties bypass elections |
| numeric hardware setters | classify param by protected register, clamp positive request to min(board,parsed/profile); round DOWN to encoding step; reject invalid negatives; do not treat INT_MAX as no programming | different mode enables or raw writes can bypass these setters |
| raw write boundary | reject out-of-bound protected bytes in scalar, merged masked and every byte of batch spans; reject wrap/size errors before any write | three numeric registers are not all current-selection/enable controls |
| enable/mode ownership | while suspended/charging disabled, write bounded numeric caps, select proved bounded mode, read back; enable only after all readiness/acknowledgement checks; any error latches inhibit | hardware ordering/mode semantics must still be proven for actual PMI632 |

For full-byte numeric registers, caps are raw40 at0x1061(FCC) and0x1370(USB), raw80 at0x1070(FV). Lower caps use floor conversion. Masked writes must read/merge/check under one charger-local lock used by every protected writer; stale cached read/merge values are unacceptable. Batch guard prevalidates every protected byte and address range; physical partial write failure retains inhibit, never releases it. Raw invalid writes reject rather than silently synthesizing unrelated control bits. Guards must also block all charge-enable/unsuspend/autonomous-mode changes until ready; accepted reducing inhibit operations need a separately audited safe path even before config is valid.

INT_MAX/no-voter: translate to a validated finite limit and explicitly program it in a proved bounded mode; never use the donor skip-programming branch. Numeric conversion must avoid signed wrap, unexpected cast or generic max substitution. SDP fixed selectors must not exceed a lower configured budget. Validate float range before encoding (minimum3.6 V in donor descriptor); rounding is downward, never upward.

Parallel: no automatic enable by provider discovery/PL_DELAY/USB events. Require verified absence of another charging path or a permanently inhibited peer with acknowledged safe state; otherwise stay inhibited. A parallel backend would need independent bounded setters, aggregate FCC sequencing and removal of the50 mV FV uplift. Do not assert such a backend is implemented here.

Handover invariant to prove: before any port operation can increase charging permission, input suspend and charge disable are acknowledged, bounded caps/mode are established and read back, profile/batt-id/JEITA/temperature/thermal producer are valid, no peer can violate aggregate limits, and an I/O failure cannot clear inhibit. Guards and ownership must exist before smblib_init/qcom_batt_init create callbacks and acquire name-based supplies, not merely at the later init_hw call. Firmware charge state BEFORE the first acknowledged inhibit is outside the driver request model and currently UNKNOWN. If the requirement includes physically<=2 A from firmware boot onward, a bootloader/PMIC startup contract is additionally required; do not claim early probe failure controls that state.

tests/design-model.h proves integer/raw request rejection and the required acknowledgement truth table only. It is not a production wrapper or a register-mode emulator. Because no actual mode/enable handover or peer closure was integrated/proven, USB remains NOT SAFELY_BOUNDED. This design does not authorize resuming six-file SMB5 work.
