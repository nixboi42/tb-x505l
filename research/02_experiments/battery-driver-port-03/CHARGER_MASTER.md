# Charger-master interface audit

Status: required, UNPORTED. No callback stub or fake provider was introduced. battery.c must remain in the eventual SMB5 closure even if a physical parallel charger is absent.

| Interface | Donor contract | Native mapping / decision |
| --- | --- | --- |
| Registration | qcom_batt_init(smb_version), global the_chip; creates FCC/FV/USB_ICL and parallel votes | THIN_COMPAT_WRAPPER: explicit master owner attached to smb_charger; one implementation, native Phase-A election functions |
| Charger lookup | name-based main, battery, usb, dc, parallel supplies | DIRECT_NATIVE_API for standard supplies with power_supply_put; private typed peer association needs lifetime protocol |
| Property forwarding | pl_fcc_vote_callback, pl_fv_vote_callback, usb_icl_vote_callback set main limits; settled input/parallel mode private reads | THIN_COMPAT_WRAPPER: typed main/master operations plus native standard properties where identical; never numeric private enum casts |
| Notifications | power_supply notifier -> delayed status work -> vote/forward paths | DIRECT_NATIVE_API; unregister notifier before draining all queued users |
| Subordinate charger | discover parallel modes, split current, taper/FCC stepping, disable/unavailable votes | THIN_COMPAT_WRAPPER if provider exists; optional hardware is UNKNOWN, retain absent-provider disable policy and error propagation |
| Wake source | wakeup_source_register(name), hold during taper/step work | DIRECT_NATIVE_API with device argument on current kernel; use scoped owner and balanced hold/release |
| Class sysfs | embedded class owner/class_attrs/attributes | THIN_COMPAT_WRAPPER: current class_groups and native lifetime; do not graft global power_supply ABI |
| Removal | cancel selected work; notifier unregister; destroy elections; free singleton | BLOCKED as copied: incomplete work/class/reference draining and cross-owner election destruction need an explicit protocol |
| USB/pogo | main supply requests use subtype/APSD/POGO/THUB input mode and AICL selection | BLOCKED pending real device-scoped board role/ID provider; master must not synthesize a charger type |

Borrowed find_votable references do not extend lifetime (Phase-A header documents this). smblib_destroy_votables destroys usb_icl_votable even though battery.c owns it, then qcom_batt_deinit destroys it again: copied donor cleanup cannot be retained verbatim. smblib init failure also lacks full unwind. qcom_batt_init can return zero after failed wake-source allocation and returns directly after a later voter failure; native adaptation must correct both propagation and cleanup. These are source-review findings, not runtime executions.

Required lifetime sequence: disallow new private peer requests; unregister each notifier/event provider; synchronize callbacks; cancel every work item/alarm (including arb_monitor and pl_taper); unpublish class/supply interfaces; disconnect typed peers; destroy consumer-owned elections only; release supply/OF references; master destroys its FCC/FV/USB_ICL voters once, last; release wake sources and state. Error unwind follows the same ownership reverse order. Consumer callbacks run under the Phase-A election mutex: use locked queries and audit cycles/reentrant votes.

No SMALL_FRAMEWORK_EXTENSION was implemented. A scoped private peer/event interface may be needed; it must not modify global property enums or the broad power_supply core.
