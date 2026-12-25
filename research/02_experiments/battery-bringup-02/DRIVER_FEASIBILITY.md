# Driver feasibility

Decision: **DRIVER_AND_DT_REQUIRED**. Current7.1.3 has usable core PMIC/SPMI/ADC infrastructure but no demonstrated usable PMI632 SMB5/QG stack. DT-only work cannot resolve the missing consumer support.

| Component | Actual running evidence / inspected source | Result |
| --- | --- | --- |
| SPMI arbiter/MFD/ADC5 | Enabled running config and bound devices | Available |
| SMB5 qcom,qpnp-smb5 | No running registration or observed symbols; absent inspected RELATED_SOURCE match tables and config symbol | Missing in inspected source; exact shipped source UNKNOWN |
| QG qcom,qpnp-qg | No running registration or observed symbols; absent inspected RELATED_SOURCE match tables and config symbol | Missing in inspected source; exact shipped source UNKNOWN |
| Enabled SMB2 qcom_smbx.c | Matches PMI8998/PM660 | Incompatible with stock PMI632 SMB5 |
| Enabled SMBCHG qcom-smbchg.c | Matches PMI8950/PMI8994/PMI8996 | Incompatible |
| Enabled pmi8994_fg.c | Matches PMI8994/PMI8996 | Incompatible with PMI632 QG |
| Downstream battery-data parser / SOC stack | No usable target-compatible stock parser demonstrated | Requires design/port audit |

Authority: baseline/current/live.config, baseline/raw/02-live-driver-audit.txt, baseline/KERNEL_SUPPORT.md, baseline/source-audit/ match tables. Absence of registration alone would not prove absent unbuilt code; the related source and config audit supply additional evidence. No compile/link feasibility claim is made for unavailable exact shipped source.

Related4.9 source Makefile shows SMB5 comprises step-chg-jeita, battery, qpnp-smb5, smb5-lib, pmic-voter, storm-watch, schgm-flash. QG comprises qpnp-qg, pmic-voter, qg-util, qg-soc, qg-sdam, qg-battery-profile, qg-profile-lib, fg-alg. Their dependencies include downstream revid/ADC APIs, extra power_supply properties/votables, vendor battery-data parser, shared charger/gauge notifications and PMIC SDAM. Existing mainline ADC5 and SDAM infrastructure may be reused after mapping, not through unreviewed API aliases.

QG also exposes a character device to userspace (qg_device_read/write/poll). Full SOC algorithm behavior and any vendor userspace dependencies must be audited before claiming usable capacity reporting; a voltage-only power_supply node does not establish QG equivalence. Stock thermal-engine.conf is userspace policy and is not automatically recreated by copying a DT. Signed termination-current semantics and supplier beta/raw threshold relationships must survive any implementation.

Feasibility conclusion: a scoped SMB5/QG adaptation is technically investigable from recovered resources and related source, but this task neither starts the port nor claims a drop-in port builds or is safe. Missing DT + missing compatible consumers requires both driver work and subsequent separately reviewed DT/profile integration.
