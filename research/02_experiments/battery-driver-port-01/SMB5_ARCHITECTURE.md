# SMB5 architecture and minimum safe scope

SMB5_PORT_MAJOR. qpnp-smb5.c holds struct smb5 (smb_charger + DT properties), subtype parameters, platform probe, power supplies and IRQ descriptors. smb5-lib.c owns most register behavior, detection, work, votes and notifier integration. battery.c is required even for the main charger because it creates FCC/FV/USB_ICL votables and their callbacks; it is not merely an optional parallel charger.

| Function / component | Role | Basic safety scope |
| --- | --- | --- |
| smb5_chg_config_init | Revid/subtype, parameter steps, workaround flags; PMI632 subtype0x25 | Required; verify revision/errata; generic ICL limits can be3A despite board2A DT |
| smb5_parse_dt | Limits, flags, thermal array, GPIOs; optional property defaults | Required; promote validated board limits to checked prerequisites |
| smblib_init + qcom_batt_init | Work/notifiers, master callbacks, votables, JEITA initialization | Required; port dependencies and failures, not only top-level calls |
| smblib_read/batch_read/write/masked_write | Parent regmap and protected writes | Required; preserve secure-write sequence, byte widths and error propagation |
| smb5_init_hw | Charger options, connector mode, current/float votes, APSD, mitigation, watchdog, termination, recharge and OTG initialization | Writes hardware and explicitly removes charging-disable vote; not a passive probe |
| usb / main / pc_port supplies | Input detection, reported type/current/voltage and main charger parameters | Keep necessary master APIs; route vendor controls internally rather than grafting enum values into core |
| battery supply | Owns /sys/class/power_supply/battery; delegates voltage/current/capacity/temp to bms/QG | Required coherent owner; QG alone registers bms, not this directory |
| APSD / BC1.2 / AICL / weak-adapter/OV workarounds | Detect input capability, insertion/removal, safe input limiting | Required for safe basic USB charging; preserve subtype paths |
| FCC/FV/USB_ICL/CHG_DISABLE votes | Enforce profile/hardware/thermal/debug/fault ceilings | Required, including all direct-register bypass paths and negative/no-vote semantics |
| step-chg-jeita / jeita_update_work | Software range policy plus supplier raw hard/soft JEITA thresholds | Required for exact selected stock flags; no profile match must inhibit charge |
| thermal mitigation and die-temp hardware control | Platform current reduction and overtemperature actions | Required; OEM screen/call hooks need explicit replacement/equivalence review |
| smb5_request_interrupts and storm-watch | Name-based threaded IRQs; unplug/UV/OV/temperature/watchdog/fault handling | Required named resources and wake behavior; preserve storm/fault recovery |
| Watchdog / timer state | Related code defaults bark64seconds and sets bite8seconds, clears bite-disable-charging bit | Required audit; these are related-source defaults, not established exact runtime settings; safety timer DT override absent |
| schgm-flash | Called unconditionally on PMI632 hw init; reserve/check flash interaction | User flash activation can be deferred; initializer coupling cannot simply be deleted |
| HVDCP / QC / PD / Type-C policy | Advanced input/role states; exact DT has hvdcp-disable | Keep capability gating; no HVDCP enable or3A fallback; do not assume a Type-C port from the peripheral name |
| OTG/pogo/Y-cable | Board GPIO/USBID state, source/backfeed control | Required wherever physical routing uses it; may remain inactive only after routing/capability proof |
| Parallel/Qnovo/moisture advanced controls | Generic platform support beyond selected flags/topology | Candidate deferred features, only after call/state dependency proof; do not enable generic SMB1355 overlay |

Probe sequence is parse→smblib/init providers→regulator/extcon→smb5_init_hw→power-supply registration→initial-status handlers→IRQ request→post-init. It programs hardware before all reporting/IRQ resources are ready. Merely setting a hypothetical `charging-disabled` DT property is insufficient; none is a demonstrated passive-probe switch in this source. Future implementation needs an audited persistent inhibit vote and ordering guard before any write/control path, including notifications, delayed work, IRQ, suspend/resume and error unwind. Such a controlled probe still changes hardware and is a later authorized stage, never called read-only.

Maintain stock board ceilings4.4V/FCC2A/USBICL2A and thermal table. All generic3A/HVDCP/Type-C and profile-default paths must be checked; the existing source's hardware maximum is not the board's approved maximum. Validation gates and bounds enforce supplied stock configuration; they do not replace Qualcomm charger control with a new algorithm. Termination raw0xffffff56 requires signed-170mA interpretation and existing signed 16-bit/big-endian register conversion; do not change to unsigned or merge it with QG270mA.

Known donor error-path review items: jeita_update_work sets jeita_configured=true even on its `out` failure path; NULL profile is not consistently distinguished from ERR_PTR; thermalcall store can return an uninitialized retval. Fixing these before enablement is control/error hygiene, not permission to tune charging values. Current stock configs/binaries are evidence; source defaults and board-private behavior remain related-source interpretations.
