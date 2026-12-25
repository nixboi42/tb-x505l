# Missing and invalid configuration

These are intended adaptation rules; the donor does not currently enforce all of them. Reject before publishing writable supplies/IRQs/work, before library setup can create callbacks or acquire an existing main/parallel supply, and before normal init_hw. Use a persistent driver-local inhibit once hardware ownership is acquired; never rely on a transient vote that disconnect or reinit removes.

| Missing/invalid input | Required result |
|---|---|
| Charger node/subtype/mandatory safety property | probe error (-EINVAL/-ENODEV as appropriate), no normal initialization or enable |
| USB ICL/FCC/FV missing, malformed length/units, nonpositive, above board ceiling | parse error; no donor -EINVAL sentinel -> firmware/default fallback; supported FV must also be>=3.6 V |
| Thermal table missing/malformed | parse error; require exact six stock cells, proper byte length, monotone valid values, all<=2 A; level6 is disable, not table[6] |
| Battery-data/profile absent or no match | defer if provider may legitimately appear; otherwise fail; if loss occurs after ownership, retain charge disable/input suspend |
| Batt-id absent, unreadable, outside matching range or ambiguous supplier | no chosen profile, no normal charging enable; no default ATL or nearest out-of-range substitute |
| Thermistor/provider conversion or supplier JEITA ranges/thresholds invalid | truthful readiness=false; inhibit; no synthetic25 C or copied other-supplier codes |
| Thermal producer absent, stale sample/request, invalid level, stale levelzero | inhibit; stale/initialzero cannot release latch |
| Register write/readback/vote/callback failure | propagate error; retain inhibit; never mark jeita_configured/config_is_read/armed on failure |
| Unreviewed peer/autonomous mode | inhibit rather than assuming a PMI632 numeric clamp covers it |
| Removal/suspend producer loss | stop new permission-increasing requests, retain inhibit, synchronize work/IRQs/provider references; no observer removal clears a thermal vote |

Retry/defer is not readiness. A validated lower platform limit is preserved. Exact stock2 A/4.4 V is allowed only after all safety readiness conditions. Release after levelzero requires a fresh valid thermal recovery plus valid profile and bounded hardware transaction, not merely a userspace write or a framebuffer notification.

Distinction: probe failure before ownership means this port issued no requests. It DOES NOT prove firmware already disabled physical charging. If first inhibit cannot be acknowledged, fail and report unknown hardware state; no logical error return can guarantee a failed SPMI transaction turned hardware off. This unresolved startup boundary is documented, not tested on the tablet.
