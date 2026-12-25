# One recommended next action

Prepare a scoped PMI632 SMB5/QG driver-port design for the current7.1.3 tree, using the recovered exactX505X resources and shared stock values. This is **DRIVER_AND_DT_REQUIRED**; begin with driver/API/dependency design before any DT enablement. Do not deploy or change charger settings during that design.

## Minimal future patch design (documentation only)

No actual DT patch or driver port was created here. After compatible drivers and selector behavior exist, keep future DT/profile changes separate from driver commits:

**0001 — PMI632 SMB5/QG DT topology.** Reuse existing PMI632 USID2/3 parent and controller. Describe SMB5 blocks1000/1100/1200/1300/1500/1600 and QG4800/SDAMb100 with exact named IRQ/resource map. Flasha600 is stock evidence, but its enablement is not required to obtain battery/charger reporting; port design must account for any consumer coupling. Resolve real revid, IIO battery-ID/thermistor channels, USB/VBUS/DPDM and board GPIO dependencies to target binding schemas. Create stable target labels instead of copying stock phandle numbers. Do not substitute SMB2/SMBCHG/PMI8994-FG compatibles. Keep consumers disabled until the complete driver/profile prerequisites exist; topology-only enablement must not start charging with implicit defaults. Do not enable generic SMB1355 overlay hardware without presence evidence. Avoid changes to display/GPU and unrelated regulators.

**0002 — Validated X505X battery profiles.** Add exact ATL4850 and Sunwoda4850 data with full FCC/OCV/impedance and temperature tables, raw beta/JEITA codes and56/21kohm+15%ID definition. Link both QG and charger to this container. Retain a validated resistor-based selector and explicitly handle no valid match; do not force ATL based solely on today's estimate. Preserve exact4400000uv float,2000000ua FCC/ICL, JEITA lower limits, recharge4350mV/99SOC and signed-source termination semantics. Make this profile support a prerequisite to enabling topology consumers. No different current/voltage/thermal tuning belongs in either patch.

Driver implementation commits would precede these two DT/profile changes and remain separately reviewable. Static acceptance must include exact target source identification, match/resource/schema correctness, dependency/API mapping, unit/sign checks, selector boundary/no-match behavior and full LUT checks. Later hardware validation/deployment is outside this task and must preserve the known display baseline. No reboot, module loading, firmware install or parameter write occurred here.
