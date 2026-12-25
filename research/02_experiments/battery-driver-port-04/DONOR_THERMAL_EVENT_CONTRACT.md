# Donor event contract

Evidence labels in this report are DONOR_SOURCE_EVIDENCE. Sources are pinned to related Lenovo commit 115aa7f0b35f16fda3c7f3b9b08715471849cc25 (4.9.122 branch); this is not a claim of exact S001149 4.9.205 source identity. Additional framebuffer producer files and SHA256 retrieval receipts are in raw/donor-producer-retrieval.json. Charger sources are exact copies of preserved Phase-03 staging.

| Item | Exact source contract |
|---|---|
| Header | include/linux/fb.h, preserved as raw/donor/fb.h:147,162 |
| Restore event | FB_EARLY_EVENT_BLANK = 0x10, accepted only with FB_BLANK_UNBLANK = 0 |
| Relax event | FB_EVENT_BLANK = 0x09, accepted only with FB_BLANK_POWERDOWN = 4 |
| Producer | drivers/video/fbdev/core/fbmem.c:1056 fb_blank |
| Transport | fb_notify.c blocking fb_notifier_list; fb_notifier_call_chain |
| Callback | qpnp-smb5.c:3052 thermal_notifier_callback |
| Registration | lct_register_powermanger:3072 -> fb_register_client under CONFIG_FB |
| Unregister | lct_unregister_powermanger:3082 -> fb_unregister_client |
| Payload | struct fb_event { struct fb_info *info; void *data; }; data points to fb_blank's stack int blank |
| Consumed fields | ev_data->data -> int blank; ev_data->info is ignored, with no framebuffer/panel filtering |
| Worker | thermal_fb_notifier_resume_work:3036; system workqueue via schedule_work |

Complete producer-to-policy path: framebuffer ioctl FBIOBLANK (fbmem.c:1209; console_lock and lock_fb_info) -> fb_blank(info,arg) -> clamp values above POWERDOWN -> event.info=info, event.data=&blank -> blocking early chain -> info->fbops->fb_blank(blank,info) -> on return zero, blocking late chain; on failure, FB_R_EARLY_EVENT_BLANK may be emitted. SMB5 does not consume that revert event. Callback reads the payload immediately; it retains no pointer to the stack int. It stores lct_backlight_off and queues work. Worker reads current global state and either zero or the reserved request; it does not retain an immutable event history.

MDSS's fb_ops supplies mdss_fb_blank (mdss_fb.c:2472 registration). That wrapper:2111 waits for idle and invokes mdss_fb_blank_sub:2020. UNBLANK invokes mdss_fb_blank_unblank:1932 -> mdp.on_fnc -> panel power state on and backlight restoration. POWERDOWN goes to mdss_fb_blank_blank:1875 -> backlight zero -> mdp.off_fnc; its failure restores the old power state and propagates failure. The late event means that this framebuffer operation returned success; it is not a measured hardware-power acknowledgement. Already-off or missing-off-function branches can return zero. Direct calls to blank_sub from MDSS open/release, mode switching or system suspend do not pass through the generic fb_blank event producer. No blank-event producer was found in mdss_fb.c itself.

| Event/blank combination | State/policy transition | Meaning and ordering |
|---|---|---|
| early + UNBLANK | lct_backlight_off=false; queue restore work | Requested framebuffer activation, before driver operation; not proof that unblank succeeded |
| late + POWERDOWN | lct_backlight_off=true; queue zero-level work if not in call | Successful framebuffer blank operation, after driver operation; intended full blank path |
| early POWERDOWN, late UNBLANK, NORMAL/VSYNC/HSYNC blank, revert, FB suspend/resume | ignored | No SMB5 state transition |

Thus this is framebuffer blank/unblank request/completion semantics. It approximates panel/display state for that path. It is not a universal backlight brightness, screen interactive, userspace compositor, panel-power or system-suspend contract. A userspace ioctl can cause it, but the source does not establish every Android UI transition or every production call site.

Asynchronous caveats: early restoration can execute after the display is already on; repeated events coalesce; the worker sees the latest global state. Registration ignores errors. Probe initializes the reserved level and zero level to 0 and backlight_off=false after other initialization, then registers. Removal unregisters but smblib_deinit cancels bms/JEITA/parallel work, not fb_notify_work. A future adapter must synchronize lifetime and inhibit before removal, rather than copying this stale-work risk.

Effect path: callback -> worker -> smblib_set_prop_system_temp_level (smb5-lib.c:1874). External requests (LctThermal=0) update lct_therm_lvl_reserved. Positive requests are suppressed whenever backlight_off && LctIsInCall==0, including disable level six. Worker sets LctThermal=1 to avoid overwriting the reserved request; off/no-call uses lct_therm_level=0, otherwise the reserved request. The thermalcall sysfs store:3016 changes LctIsInCall only, queues no work, and has an uninitialized success return. It is not a reliable instantaneous call-state restoration boundary.

| Action | Votable/client/value | Condition and downstream effect |
|---|---|---|
| charge disable | CHG_DISABLE / THERMAL_DAEMON_VOTER / enabled=true, value=0 | level==thermal_levels (6); SET_ANY -> smblib_chg_disable_vote_callback:1332 -> CHARGING_ENABLE_CMD_REG mask clears enable bit |
| release disable | same client / enabled=false | every applied level below 6; ignored vote failure in donor |
| release FCC mitigation | FCC / THERMAL_DAEMON_VOTER / enabled=false | applied level0 |
| FCC mitigation | FCC / THERMAL_DAEMON_VOTER / enabled=true, thermal_mitigation[level] | applied levels1..5; 1.5,1.0,0.8,0.5,0.2 A; final vote failure ignored in donor |

FCC is a MIN votable created by battery.c:1583. Its pl_fcc_vote_callback:603 reruns PL_DISABLE, whose callback/stepper splits or forwards CONSTANT_CHARGE_CURRENT_MAX to main/parallel. main setter:1123 -> smblib_set_charge_param -> CHGR_FAST_CHARGE_CURRENT_CFG_REG -> smblib_write. In single-main disabled-parallel branch battery.c:1162 forwards total FCC to main. Parallel mode additionally involves its own provider; it must not be assumed bounded by a PMI632-only setter.

USB ICL: no direct vote or setter from this display path. Charger die/connector temperature thresholds, battery thermistor/JEITA, quiet sensor thresholds and polling: no direct change. Stock thermal engine samples quiet-therm-adc every 5000 ms independently. Work scheduling: system workqueue, with downstream FCC/parallel work possible. Suspend: no direct PM vote, PM callback or polling change from these two events. Work timing during suspend is not a safety acknowledgement.

Purpose: screen-off charging throughput/thermal-budget relaxation, with call-state exception. Safety impact: real FCC and charge-enable permission changes, so it is not optimization-only in its consequences. Keeping stricter mitigation is supportable; fabricating a post-poweroff event or silently removing all thermal voting is not.
