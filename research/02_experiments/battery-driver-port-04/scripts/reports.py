import json,pathlib
R=pathlib.Path(__file__).resolve().parents[1]
docs={}
docs['00-SUMMARY.md']='''# USB_FALLBACK_SAFETY_BLOCKED

Static semantics assessment completed; SMB5 remains SAFETY_SEMANTICS_BLOCKED. No Phase-B production file, patch, kernel module, probe or deployment was created. Phase A remains PHASE_A_COMPILE_COMPLETE. The existing Phase-B worktree and working display stack are unchanged.

The two missing donor events are FB_EARLY_EVENT_BLANK (0x10) with FB_BLANK_UNBLANK, and FB_EVENT_BLANK (0x09) with FB_BLANK_POWERDOWN. The former queues restoration before the framebuffer driver's unblank operation; the latter queues relaxation after a successful framebuffer blank operation. Actual FCC/CHG_DISABLE changes are asynchronous and not guaranteed to finish before display activation. They are not system suspend notifications.

The callback gates a thermal-budget charging optimization. Its effects are safety-relevant: screen-off handling can remove an FCC limit and clear a level-six charging disable request. It does not alter battery JEITA thresholds, connector policy or sampling. A charger-local conservative latch, independent of display/call state and released only by a fresh validated thermal level zero, is a SAFE_STRONGER_EQUIVALENT of the mitigation permission contract. This resolves thermal semantics for that explicit policy, with slower charging during recovery. Exact stock display relaxation is not reproduced.

Target 7.1.3 DOES have drm_panel_add_follower/remove_follower and prepared/enabled/unpreparing/disabling callbacks. Phase 03's narrower legacy-name search missed them. Their ordering is unsuitable for faithful screen-off relaxation: off callbacks precede power-off, and removal invokes them while the panel may remain on. The working INX panel sends display-on within prepare, before panel_prepared. No exact early-unblank/post-successful-powerdown observer was found. FB notification registration remains, but both blank events and their producers are removed. PM/DRM-client/backlight events are not equivalents. The chosen stronger policy needs no display registration or new display ABI.

The 3 A fallback is a persistent software ceiling, not a pre-DT hardware write: zero allocation -> smb5_chg_config_init -> hw_max_icl_ua=3000000 -> parse_dt reads usb_icl_ua=2000000 without fixing hw_max_icl_ua -> init_hw casts USB_ICL/HW_LIMIT -> later main power-supply callback -> smblib_set_icl_current -> parameter encoder -> regmap_write. No vote using that value precedes parse completion. The later path permits 3 A if no smaller vote wins, and the main setter can bypass the vote. This is a source-allowed path, not evidence that exact stock normally draws 3 A. Valid stock DCP and other protocol votes can limit it to 2 A or less.

Chosen ceiling DESIGN: required validated board/profile data, immutable 2 A USB/FCC and 4.4 V FV votes/descriptors, final numeric request clamps, protected raw write/mask/batch rejection, an explicit inhibit/readback/enable transaction, and no unreviewed parallel or autonomous path. The INT_MAX branch currently skips numeric ICL programming; a clamp in the parameter encoder alone cannot close it. Parallel FV currently adds 50 mV. Bootloader-owned charging state is UNKNOWN. A passing host model does not prove those paths are integrated or that PMI632 mode changes cannot transiently bypass a programmed register. USB cannot yet be classified SAFELY_BOUNDED.

Missing/malformed safety-critical DT/profile/batt-id/thermal data: reject configuration and retain inhibit once hardware ownership is acquired; never use a firmware-read or 3 A fallback. Early probe failure makes no port requests, but does not prove inherited firmware charging is physically off.

Tests: 7,424,054 assertions PASS, ASan/UBSan PASS; final host build and separate model -Wconversion type check have zero warnings;28 source/config checks PASS. Five exact donor function bodies characterize events, coalescing, thermal votes and encoding; 262,144 six-step event/work/request sequences verify the stronger policy. Numeric and raw full/mask/batch boundaries, missing/invalid configuration, every mitigation level, removal and all handover acknowledgement combinations are covered. These are memory-only specification tests, not an integrated driver/hardware certification. All6,075 files in the five prior manifests verified unchanged; Phase-B HEAD/config/source remain unchanged and its status is clean (VERIFICATION.json).

Thermal event: SEMANTICS_RESOLVED (conservative policy design). USB fallback: NOT SAFELY_BOUNDED. Resume gate: CLOSED. Primary classification: USB_FALLBACK_SAFETY_BLOCKED. One next action: complete the offline PMI632 inhibit/mode/enable transaction proof described in NEXT_ACTION.md before any Phase-B prototype or broad port.
'''
docs['DONOR_THERMAL_EVENT_CONTRACT.md']='''# Donor event contract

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
'''
docs['STOCK_THERMAL_EVENT_EVIDENCE.md']='''# Exact stock and related-source evidence

Existing matched S001149 DT/config/vendor policy from bringup-02 was reused; no firmware download, DT selection, profile/dependency reanalysis or device session was performed. Only five relevant members were extracted read-only from the preserved vendor.img. Image SHA256 23907b2dc4b35dac04d446400940d6f7f856e9a5394752cd583bcc6229445e30 matched the previous receipt. Members/hashes and extraction limitations are in raw/vendor-member-extraction.json. Exact producer code is related Lenovo source, not recovered production kernel source.

| Label | Finding | Supporting artifact |
|---|---|---|
| EXACT_STOCK_EVIDENCE | FB=y, FB_NOTIFY=y, FB_MSM/MDSS=y, DRM not set; stock uses the framebuffer/MDSS configuration | raw/stock/dt/x505x/stock.config |
| EXACT_STOCK_EVIDENCE | Battery monitor policy: quiet-therm-adc; sampling5000; thresholds40000/42000/44000; clears38000/40000/42000; actions battery; action_info2/4/5 | raw/stock/firmware/x505x/vendor/etc/thermal-engine.conf |
| EXACT_STOCK_EVIDENCE | quiet-therm-adc uses user_space governor and phandle/channel 0x8c/0x53; quiet-therm-step uses same sensor with step_wise and passive1000 ms | raw/selected-contract-nodes.json, full matched DT snapshot |
| EXACT_STOCK_EVIDENCE | Charger caps USB/FCC2,000,000 uA, FV4,400,000 uV; six exact thermal cells; SW JEITA, step charging and HW die mitigation flags | same matched DT |
| EXACT_STOCK_EVIDENCE | thermal-engine service class main/root; explicit persist.usb.chgdisabled writes charging_enabled 0/1 | raw/vendor-extract/etc/init/hw/init.target.rc:99,102,134 |
| EXACT_STOCK_EVIDENCE | Matched thermal-engine binary contains battery/system_temp_level path and battery mitigation/init-level-zero messages | raw/stock-thermal-binary-strings.txt; binary SHA in extraction receipt |
| EXACT_STOCK_EVIDENCE | Binary also contains fb0/msm_fb_thermal_level; this proves a string's presence, not a connection to SMB5's display callback | same strings |
| DONOR_SOURCE_EVIDENCE | THERMAL_CONFIG_FB defined in smb5-lib.h:111; FB early-unblank and late-powerdown callback registered under CONFIG_FB | raw/donor sources |
| DONOR_SOURCE_EVIDENCE | Donor battery descriptor exposes CHARGE_CONTROL_LIMIT/MAX and uses setter for CHARGE_CONTROL_LIMIT, whereas SYSTEM_TEMP_LEVEL appears in writeability switch only | qpnp-smb5.c:1340,1552,1650 |
| INFERENCE | quiet sensor policy manages a board/skin-related charging budget independently of supplier battery thermistor data | shared quiet sensor DT/cooling maps plus vendor policy; physical sensor placement is not established |

Important ABI gap: exact production thermal-engine's system_temp_level string does not establish a working interface to the related donor descriptor's charge_control_limit. Strings do not prove successful opens/writes, runtime call state or production-kernel notifier timing. No thermalcall writer was found in the five extracted relevant init files or selected binary strings; this is a scoped negative result, not proof no application writes it. Stock init can request charging_enabled=1; an eventual port must route enable through its inhibit gate.

There is no exact-stock evidence here of DRM/panel notification, or of suspend/resume replacing the framebuffer contract. Related fbmem/MDSS source proves the event producer's ordering, not the exact 4.9.205 compiled implementation. Exact runtime display relaxation remains unverified. The chosen stronger policy does not need it: missing/unusable thermal producer or unknown profile must leave charging inhibited. No production binary was executed.
'''
docs['TARGET_NOTIFICATION_APIS.md']='''# Target 7.1.3 APIs and working native display

Sources are snapshots of clean Phase-B HEAD 30570021083af89e2deb4803f2d8d7eff1ca71cd, including accepted config. Permanent working display evidence was reused from display-permanent-01: native MSM DRM/KMS, INX ili9881c panel, DSI-1, Phoc/Phosh, 800x1280 ~60 Hz, three previously validated boots. No new display or device check was performed. Static call-path reachability is distinguished from an observed live callback.

| Candidate | Availability/registration/lifetime | Context, payload and ordering | Working path and match |
|---|---|---|---|
| FB notifier | fb_register_client/fb_unregister_client present; FB/FB_NOTIFY enabled | Blocking notifier; struct fb_event; native fb.h retains only framebuffer registered/unregistered events. fb_blank:383 performs driver op and backlight/LCD/LED helper notifications, no early/late blank chain | Registration events may describe DRM fbdev emulation, but not compositor KMS blank transitions. Both required constants/producers absent. NOT_EQUIVALENT |
| DRM panel follower | drm_panel_add_follower/remove_follower and devm_drm_panel_add_follower present; DRM_PANEL=y; requires follower device's panel fwnode reference | struct drm_panel_follower* payload, int callback return; sleepable panel->follower_lock mutex context. Prepared/enabled AFTER operations; unpreparing/disabling BEFORE operations. Failures logged; removal invokes off callbacks on an enabled/prepared panel without powering it off; registration replays current prepared/enabled callbacks | Native DSI next_bridge attachment -> core panel bridge atomic_pre_enable/enable/disable/post_disable -> drm_panel_prepare/enable/disable/unprepare -> followers. A properly bound follower would run along this source path, but none was registered here. States available; required early-on and successful post-off ordering missing. NOT_EQUIVALENT for relaxation |
| DRM client | drm_client_init/register/release; drm_client_funcs hotplug/restore/suspend/resume/unregister | drm_client_dev*; clientlist_mutex, process context. Restore on lastclose, hotplug on topology event, suspend/resume on device client events | These are not every CRTC active/off atomic commit by Phoc. Native common helper/device paths can invoke suspend/resume; no per-screen early-unblank/postblank guarantee. NOT_EQUIVALENT |
| PM blocking notifier | register_pm_notifier/unregister_pm_notifier, CONFIG_PM_SLEEP | unsigned PM_SUSPEND_PREPARE/PM_POST_SUSPEND; NULL event data; process context under blocking notifier. PREPARE before task freezing; POST after resume or suspend failure unwind | System power operation, independent of ordinary screen blanking. PREPARE can happen while panel is still on; POST need not activate screen. NOT_EQUIVALENT |
| Device suspend/resume | dev_pm_ops via normal driver binding, no standalone screen-observer registration | struct device*; ordering depends on PM dependency graph; error/rollback possible | Only device/system/runtime PM, not all compositor blanking. NOT_EQUIVALENT |
| Early suspend | register_early_suspend absent in searched pinned include, video, GPU, power source | No callable API/payload/order | NOT_EQUIVALENT; cannot invent an API |
| Backlight | backlight_enable/disable and update APIs exist; no backlight_register_notifier observer found | Brightness update uevents identify sysfs/hotkey updates; fb_bl_notify_blank invokes registered backlight helpers directly; no charger pre/post panel observer | Brightness zero does not prove panel power-off; cannot infer donor event timing. NOT_EQUIVALENT |
| Thermal zone/cooling request | thermal framework available; driver-specific cooling ops take cooling_device*/state when registered | Thermal mitigation request, not display state; polling/source/lifetime must be explicitly bound | Can feed retained thermal constraints in chosen design; does not recreate blank events. SAFE_STRONGER_EQUIVALENT only for conservative constraint policy with valid producer, not exact display mapping |

Key source details: drm_panel.c:114,160,216,266,594,639; include/drm/drm_panel.h follower funcs; bridge/panel.c:113..186; msm/dsi/dsi_manager.c:437 attachment; INX panel:295 prepare and317 unprepare. INX .prepare invokes its on routine, including DCS0x29 (display-on) before returning. Thus panel_prepared is already after display-on command, even though generic panel designs may delay visibility to .enable. This concrete working path invalidates assuming prepared equals early unblank. INX has no .enable/.disable callbacks; core follower and backlight sequencing still occurs, but actual DCS off is in unprepare.

Extended API scan is retained in raw/target-extended-api-search.json. Its seven drm_register_client substring matches are Tegra-only tegra_drm_register_client functions, not a generic/MSM display notifier. No drm_panel_notifier_register/msm_drm_register_client was found. Panel followers were a real API missed by Phase03; their presence does not make them equivalent.

Chosen design registers none of these display/PM observers. It consumes validated thermal requests in the charger-local policy entry. No display source, generic framebuffer/DRM core, DT panel coupling, power_supply ABI or synthetic brightness polling is needed.
'''
docs['THERMAL_EVENT_MAPPING.md']='''# Semantic mapping and safety relation

Thermal result: SEMANTICS_RESOLVED for the explicitly conservative policy below. Exact reproduction of stock screen-off charging relaxation remains unsupported. No SAFE_WEAKER_EQUIVALENT is accepted.

| Donor event | Donor meaning / required ordering | Target candidate | Semantic / timing match | Classification / safe use |
|---|---|---|---|---|
| EARLY + UNBLANK | Requested framebuffer activation; store active before driver on; queue reserved level | fb_register_client | No native blank producer/constants | NOT_EQUIVALENT; no use |
| EARLY + UNBLANK | same | panel_prepared/panel_enabled | On-state indication exists, but AFTER prepare/on or enable; INX already sent display-on | NOT_EQUIVALENT as exact restoration; too late if paired with relaxation |
| LATE + POWERDOWN | Successful framebuffer blank operation; store inactive AFTER driver result0; queue zero if not in call | panel_disabling/panel_unpreparing | BEFORE off; can run on removal with panel remaining on | NOT_EQUIVALENT; cannot grant relaxation |
| Both | framebuffer operation states | DRM client, PM notifier, device PM | Device/system suspend, hotplug or lastclose, not these operations | NOT_EQUIVALENT |
| Both | unknown exact4.9.205 runtime ordering | related source versus exact stock compiled kernel | Exact stock implementation not recovered | UNKNOWN for faithful runtime replication |
| Both | permission to restore or relax thermal charging constraints | Charger-local retained thermal latch; no display observer | Display ordering becomes irrelevant because no display transition releases a constraint | SAFE_STRONGER_EQUIVALENT for charging-permission policy; timing is deliberately not copied |

Proposed rule: start inhibited until board/profile/temperature producer readiness is real. A fresh valid positive thermal request updates L=max(L,request); six latches charge-disable. Level0 from a fresh validated thermal recovery resets L to0. Invalid/stale requests, producer loss, removal or I/O failure retain inhibit. Apply table[L] to FCC (levels1..5), or CHG_DISABLE (6), under serialized charger-local ownership; preserve base ceilings and all independent JEITA/die policy. Display, call, repeat, abort and removal events have no permission to clear it. No DISPLAY_ACTIVE/INACTIVE enum is exposed because actual panel/UI state is not being represented.

Why latch rather than merely always applying the newest level? If active level5 limited FCC to0.2 A, then a powerdown callback queued work that has not run, and the daemon sends level2 while off, donor suppresses it and still holds0.2 A. A naive latest-request adapter would immediately raise FCC to1 A. The latch retains0.2 A until fresh zero, covering this ordering case as well as full screen-off relaxation. It also retains level6 through positive recovery requests. Tradeoff: intermediate thermal recovery does not increase charging until the validated zero-clear condition; this can extend slow/inhibited charging. Stock vendor clear thresholds make level-zero recovery a distinct policy event, but exact delivery to the related donor ABI remains unproven.

Proof for serialized semantic actions since last valid zero: mitigation table is nonincreasing; latch is maximum accepted positive level. Donor can apply a requested level, retain an older one, or remove it via display-off zero. Latch is at least as restrictive as every retained/applied positive request in that interval; therefore its FCC permission is no greater, and its level-six disable is never relaxed by display/call changes. At an explicit zero the donor also removes its request. Tests compare actual extracted donor functions against the latch across all8^6 operation sequences including deferred/coalesced worker execution and call toggles.

Limits of proof: memory-only votes succeed; serialized action boundaries and validated source inputs are assumed. Unsynchronized donor C data races and physical register timing are not modeled. Supplier battery temperature, current response, missed/stale temperature monitoring and producer ABI are separate readiness requirements. The port must serialize its own policy and fail inhibited on errors; it must not claim a fresh zero based on donor's initial zero globals. This is a stronger constraint policy, not an exact display, scheduler or physical-runtime equivalence.
'''
docs['USB_3A_FALLBACK_AUDIT.md']='''# Persistent 3 A fallback audit

DONOR_SOURCE_EVIDENCE, pinned related source. Exact matched DT says2,000,000 uA. No hardware operation was performed.

| Sequence | Source | Value/effect |
|---|---|---|
| allocate | qpnp-smb5.c:3100 devm_kzalloc | chip->dt.usb_icl_ua=0; chg->hw_max_icl_ua=0 initially |
| identify/configure | probe:3128 -> smb5_chg_config_init:283 | PMI632 branch:324..326 chooses dt.usb_icl_ua>0 ? value : PMI632_MAX_ICL_UA(3000000) |
| parse | probe:3135 -> smb5_parse_dt:402 | qcom,usb-icl-ua read:437..440 ->2,000,000 stock, or -EINVAL sentinel on absence/read failure; dcp_icl_ua assigned:525 |
| library setup | probe:3141 -> smblib_init | voter/provider setup happens after parsing; qcom_batt_init registers work/notifiers and can acquire an existing main supply; a present parallel supply also triggers stat-sw-override register writing before init_hw. No fallback-specific vote before parse |
| hardware init | probe:3180 -> smb5_init_hw:2041 | many configuration writes, APSD/flash/mode operations occur before HW_LIMIT vote within this function, but after parsing |
| persistent vote | init_hw:2197..2198 | USB_ICL, HW_LIMIT_VOTER, enabled iff hw_max_icl_ua>0, value=3000000 |
| register main | probe:3200 | main supply becomes available after initial HW_LIMIT vote; battery.c callback returns if main_psy absent |
| initial status/post init | probe:3228,3241; post_init:2441 rerun_election | callback can forward effective value once main is known |

Only assignment to hw_max_icl_ua in the audited source is the preparse one. Parsing does not repair it. Thus it is NOT a harmless placeholder overwritten before use. It can influence a MIN election. A 3 A ceiling does not force3 A if a smaller active vote wins; normal stock DCP_CURRENT_UA and parsed DCP_VOTER are2 A, SDP/CDP/POGO/THUB can be lower. HVDCP and TypeC-high constants are3 A, though exact stock has hvdcp-disable and the target port must retain its validated connector/protocol policy. Do not use those generic branches as proof they physically occur on this stock tablet.

Preparse verdict: the local3 A value is not passed into a voter, property setter or write before parse completion. Config-init reads subtype/revid and assigns software descriptors/state; no3 A register write occurs there. Early returns on subtype/DT parse error do not run init_hw. Hardware already enabled before that point? UNKNOWN: neither preserved stock config nor this source establishes bootloader/firmware charge state. Obtaining a regmap is not disabling charging.

Afterparse verdict: a source-allowed3 A effective/request path exists, with no TB-X505X clamp. The main setter accepts direct values and bypasses voter ceilings. Numeric ICL descriptor max3 A admits it. This is UNSAFE FOR TB-X505X as a port guarantee, independently of how often the exact stock policy would choose a lower vote. Tests confirm its encoding with the exact donor parameter setter; they do not establish actual current on hardware.

Required correction design: identify subtype without using unparsed current; select immutable board2 A capability; validate mandatory DT/profile; set hw_max_icl_ua=min(parsedUSB,boardUSB) after successful validation, with no3 A board fallback. Add final numeric/raw/inhibit enforcement from CURRENT_CEILING_DESIGN.md. Missing/invalid DT must fail, not fill a hardware-read or descriptor-max default. Until all bypass/mode/enable paths are bounded in an actual adaptation, result is NOT SAFELY_BOUNDED.
'''
docs['HARDWARE_REACHABILITY.md']='''# Request-to-register reachability

| Class | Finding |
|---|---|
| A: overwritten harmless placeholder | NO: hw_max_icl_ua persists at3 A after valid stock DT parse |
| B: voter/effective influence | YES: init_hw -> USB_ICL/HW_LIMIT_VOTER3 A; MIN effective depends on other votes |
| C: programs PMI632 BEFORE parse completion | NO source path from that local value; library/vote/hardware setup follows parse |
| Later register request | YES, source-allowed: callback/property setter/parameter encoder can request3 A after parse; actual stock runtime occurrence/current unmeasured |
| Preexisting charging/autonomous current | UNKNOWN; no initial disable/readback transaction is established |

USB chain: qpnp-smb5.c:2197 vote USB_ICL -> battery.c:1599 USB_ICL VOTE_MIN with usb_icl_vote_callback:860 -> if main_psy exists, effective ICL passed through POWER_SUPPLY_PROP_CURRENT_MAX:919..922 -> qpnp smb5_usb_main_set_prop:1139 -> smblib_set_icl_current:1070 -> numeric HC branch:1099 smblib_set_charge_param(&param.usb_icl) -> clamp to donor max3,000,000 -> encode(value-0)/50,000 -> smblib_write -> regmap_write. Register USBIN_CURRENT_LIMIT_CFG_REG=USBIN_BASE0x1300+0x70=0x1370;3 A raw60;2 A raw40. Master callback initially skips missing main and later election/provider events can replay it. Callback also drops some setter errors; a port must propagate them and inhibit.

INT_MAX bypass: usb_icl_vote_callback uses INT_MAX if client==NULL. smblib_set_icl_current:1079 branches directly to set_mode without writing param.usb_icl, writes USBIN_ICL_OPTIONS_REG and override state, then unsuspends. A final clamp solely in smblib_set_charge_param misses this branch. SDP mode uses fixed100/150/500/900 mA selection bits via set_sdp_current; those permissions are below board2 A but lower parsed limits still require checking. Protocol/autonomous/AICL/mode setters cannot be certified by guarding only0x1370. Source comments saying micro-USB follows the ICL register are evidence of donor intent, not a hardware-mode invariant for all transitions.

FCC chain: FCC MIN election -> battery.c pl_fcc_vote_callback:603 -> PL_DISABLE rerun -> pl_disable_vote_callback and optional FCC stepper -> main CONSTANT_CHARGE_CURRENT_MAX -> qpnp main setter:1137 -> param.fcc ->0x1061,50,000 uA steps. Unreviewed parallel providers receive independent shares. FV chain: FV MIN -> pl_fv_vote_callback:823 -> main VOLTAGE_MAX -> main setter:1134 -> param.fv ->0x1070,3.6 V base/10 mV steps. Parallel gets effectiveFV+50,000 uV:846, so4.4 V main can request4.45 V at peer. Clamp/readiness must cover aggregate topology and peer, or leave that path disabled and unavailable to discovery/events.

Write sink audit: five charger C files (qpnp-smb5, smb5-lib, battery, step-chg-jeita, schgm-flash) have only three direct regmap write calls, at smb5-lib.c:103,109,114: scalar, bulk, update_bits. raw/write-call-inventory.json preserves119 textual call/definition occurrences, including conditional/commented code; it is an inventory, not an AST/whole-program proof. Parameter register aliases occur in the two descriptor sets in qpnp; masked and batch APIs accept dynamic addresses. A raw guard must check spans/merged bytes, not merely parameter pointer identity. Future added code and external provider/direct-parent-regmap users must be included before claiming non-bypassability.

Protected numeric byte guards alone do not prove physical current through firmware ownership, APSD/AICL/autonomous mode, USB unsuspend, charger enable, OTG/POGO switching or a secondary charger. smblib_init itself calls qcom_batt_init and installs work/notifiers; if a parallel supply exists, smblib_stat_sw_override_cfg writes a register before smb5_init_hw. Therefore inhibit and finite request guards must precede library setup as well as normal init_hw, and global name-based acquisition must not accidentally operate another main supply. The proposed handover model takes acknowledgements as inputs; it does not establish that the actual register order or hardware modes supply them. This is the remaining USB gate blocker. No assertion is made that3 A was written by stock or by this task.
'''
docs['CURRENT_CEILING_DESIGN.md']='''# Charger-local hard-ceiling design (not integrated)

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
'''
docs['FAILURE_BEHAVIOR.md']='''# Missing and invalid configuration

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
'''
docs['PROFILE_THERMAL_SEPARATION.md']='''# Supplier battery policy remains separate

All profile findings reuse bringup-02 PROFILE_SELECTION.md and Phase-A preserved bytes. No new supplier selection, conversion or profile merge was performed. raw/selected-contract-nodes.json retains both exact profile properties for this audit.

| Property | ATL | Sunwoda/LWN |
|---|---|---|
| battery-type | ATL_4850mAH_FG_averaged_MasterSlave_Jan3th2019 | LWN_Sunwoda_4850mAH_FG_averaged_MasterSlave_Jan3th2019 |
| nominal batt-id |56 kohm |21 kohm |
| thermistor |10 kohm, beta3435 |10 kohm, beta3380 |
| JEITA soft raw codes |0x257d /0x0fb3 |0x2554 /0x0fdc |
| JEITA hard raw codes |0x3733 /0x0d93 |0x36b9 /0x0dbf |
| shared maximum FCC/FV |2 A /4.4 V |2 A /4.4 V |

Retain separate supplier identity, LUT/OCV/impedance data, thermistor conversion, thresholds, initialization and truthful readiness. Shared software temperature ranges do not make raw thermistor codes interchangeable. The existing profile selector's related-source integer tolerance behavior is not newly asserted to be the exact production boundary algorithm.

The display-triggered THERMAL_DAEMON vote uses the board's six-cell mitigation budget. Battery SW JEITA, hard/soft battery thresholds, die mitigation and connector configuration are different safety layers. A stronger retained board mitigation vote can only add a restriction; it must not release a supplier JEITA vote, disable battery protection, choose a profile or write thermistor tables. Temperature cannot be inferred from display, PM state or a requested budget level. Typed actual provider readings and exact profile conversion must be available before charging is enabled.

Exact stock enables HW die mitigation and SW JEITA/step charging; connector100 kohm pull is present, but qcom,hw-connector-mitigation is absent. This does not establish an enabled connector mitigation policy. A charger-temperature or connector substitute is NOT_EQUIVALENT to the quiet thermal budget unless independently proven; none is chosen here.
'''
docs['COMPATIBILITY_DESIGN.md']='''# Minimal charger-local adaptation

Chosen thermal mapping is SAFE_STRONGER_EQUIVALENT. Use one charger-owned mitigation policy with retained level and readiness/inhibit state. Input is a validated typed thermal budget request0..6, from the explicitly integrated producer. Output is the existing local FCC/CHG_DISABLE votes. No display-state enum is exposed because it would imply a donor-equivalent display state that current APIs cannot supply.

Do not register a framebuffer callback with copied numeric macros. Do not use panel-disabling/unpreparing or PM_PREPARE to relax charging. Do not bind to generated INX internals or poll brightness. No framebuffer/DRM/power_supply core edits are required. Existing CHARGE_CONTROL_LIMIT field can carry charger-specific mitigation levels where explicitly wired; the stock Android binary's SYSTEM_TEMP_LEVEL ABI is a separate producer compatibility gap, and its mere binary presence does not make that integration valid. No new global ABI is proposed.

State ownership: per charger, not globals shared with call/display state. Serial mutex for accepted request, vote application and final hardware permission transition. Restriction applies before returning success; return failure and retain inhibit if a vote/write fails. Do not queue a relaxation that races an older restriction. If sleeping work is required by provider context, use a single serialized generation-aware worker, reject stale release generations, and confirm restriction completion before permitting enable. The host proof assumes serialized completion; it does not implement Linux worker synchronization.

Latch rule and recovery tradeoff are in THERMAL_EVENT_MAPPING.md. Starts inhibited, not default levelzero-ready. Independent profile/JEITA validity is retained. Removal first inhibits and stops new permission increases, then unregisters the actual thermal producer, synchronizes work/IRQs, and releases supplies/voters/references. No removal-time state notification can increase FCC or enable charging.

Ceiling portion must integrate init/parse, finite setters, all three raw write APIs, mode/enable/inhibit state and any peer provider. Donor's INT_MAX bypass, ignored callback errors, automatic parallel enable, FV uplift and inherited startup state prevent calling an unwired helper a hard safety ceiling. The design model tests the intended interface only.

No compile-only kernel prototype was created: the user permits one only after BOTH contracts are strongly resolved. USB is not yet SAFELY_BOUNDED, so the condition is unmet. Host executable specification files are under this output bundle only; none were copied to the Phase-B kernel worktree. No six-file production port was resumed.
'''
docs['TESTS.md']='''# Offline verification

Final result: PASS 7,424,054 assertions under Clang22.1.8 AddressSanitizer and UndefinedBehaviorSanitizer. Memory-only mocked I/O. No tablet, kernel probe, module loading or real regmap access. Final host compile uses -Wall -Wextra -Werror -Wshadow -Wformat=2 -Wstrict-prototypes, with zero warnings. Proposed model additionally passes -Wconversion syntax/type check with zero warnings.

Artifacts: tests/tests.c; tests/design-model.h; tests/donor-excerpts.h; tests/extraction-receipt.json; tests/compile.log; tests/run.log; tests/model-strict-compile.log; tests/toolchain.txt; tests/results.json; tests/static-source-checks.json. Reproduce with scripts/run_tests.py and scripts/static_checks.py inside local Debian WSL (compiler path /usr/lib/llvm-22/bin/clang). Test executable is created in /tmp, not deployed or registered as a kernel driver. Source/config checks independently verify event/order, fallback, bypass, target ordering, exact stock caps and separate supplier evidence.

Five exact donor bodies are extracted without edits: smblib_set_charge_param, smblib_set_prop_system_temp_level, thermal_fb_notifier_resume_work, thermal_notifier_callback, fb_blank. Extracted-body SHA receipts preserve line locations and source identity. Transport/work/vote/register mocks establish logical behavior, not physical timing or actual Linux workqueue concurrency.

| Test | Result / scope |
|---|---|
| early -> driver -> late; driver failure -> revert | actual fb_blank excerpt ordering PASS; SMB5 ignores revert |
| active/inactive all levels0..6 | exact donor restoration/relaxation and stronger fresh-request policy PASS |
| repeated events, coalesced work, call-state changes | actual extracted donor actions characterized; no automatic restoration solely from call toggle |
| all262,144 six-step sequences from8 operations | requests0/2/5/6, early active, late inactive, worker drain, call toggle; retained policy FCC<=donor permission at every serialized action PASS |
| unregister/removal | detached mock observer receives no events; proposed removed policy remains inhibited and rejects requests/writes; actual kernel lifetime synchronization NOT tested |
| missing node properties/profile/batt-id/thermal source/JEITA/topology | proposed validator rejects and inhibits PASS |
| malformed/negative/zero/overflow-sized limits/table | proposed validator rejects PASS; host object fixtures, not an OF parser integration |
| donor3 A fallback | exact donor parameter setter emits USB raw60; known unsafe capability CONFIRMED; bounded model maps3 A/INT_MAX to2 A |
| valid2 A and4.4 V/lower valid ceilings | exactly allowed/retained with downward quantization PASS |
| each mitigation level |0 base2 A;1..5=1.5/1/.8/.5/.2 A;6 disable; never index table[6] PASS |
| positive recovery/stale zero | latch retains stronger level until fresh validzero; stale/invalid input inhibits PASS |
| raw scalar/mask/batch | every byte0..255; all old bytes with16 mask values; overlapping spans for three numeric registers; range wrap/empty/invalidwidth rejection PASS |
| handover failures | all64 acknowledgement combinations; only all-ready combination arms; any modeled failure inhibits PASS |

Additional stricter conversion diagnostic: tests/compile-extra-conversion-check.log records the byte-exact donor's int->u8 encoding assignment warning under -Wconversion -Werror. It was not edited or hidden with warning suppressions. Final donor characterization uses standard unsuppressed warning flags above; the new model independently passes -Wconversion. This is not a zero-warning kernel build claim. Initial invocation also found no clang on WSL PATH; the existing explicit Clang22 path was then used.

Limits: numeric/raw guard tests do not model autonomous modes, actual hardware acknowledgement/order, other parent-regmap users, secondary chargers, supplier analog behavior, ABI delivery, or asynchronous C data races. There is no integrated SMB5 module to compile or test. The model's passing invariant must not be used to mark the existing source SAFELY_BOUNDED. Prior evidence/source integrity is reported separately in VERIFICATION.json.
'''
docs['RESUME_GATE.md']='''# CLOSED — SAFETY_SEMANTICS_BLOCKED

| Required contract | Result | Meaning |
|---|---|---|
| Thermal event SEMANTICS_RESOLVED | YES for conservative retained policy DESIGN | SAFE_STRONGER_EQUIVALENT; no display/call relaxation, fresh-zero recovery; exact display behavior not reproduced |
| USB fallback SAFELY_BOUNDED | NO | Persistent3 A still source-allowed after parse; no actual closed mode/enable/raw/peer integration or startup handover proof |

Primary classification (one): USB_FALLBACK_SAFETY_BLOCKED.

Resume gate stays CLOSED. No optional Phase-B kernel prototype and no broad six-file port. This is a completed static assessment with a specific unresolved electrical-control contract, not a claim that model code fixed the donor. The host model is a design specification, not code on a production request path.

Before changing this classification, establish a source-backed PMI632 transaction from first inhibit through bounded-mode readback/enable, cover INT_MAX and every mode/permission path plus all write sinks/peers, integrate the ceiling into the actual adaptation and test its paths with fault injection. Thermal producer/profile/JEITA readiness must remain mandatory. These requirements do not authorize any deployment or device action. See the single next task in NEXT_ACTION.md.
'''
docs['NEXT_ACTION.md']='''# One next action

Complete a STATIC PMI632 charging-ownership and mode-transition proof, reusing this bundle, before any optional Phase-B kernel prototype or broad port.

Trace the donor's input-suspend and charge-disable acknowledgements, APSD/AICL/HVDCP/autonomous/SDP/HC/override selection, INT_MAX, enable/unsuspend, reconnect/remove and peer paths into a complete ordered register-control contract. Identify which controls make finite USB/FCC/FV limits authoritative at every permission-increasing transition, and whether verified inhibit/readback can precede them. Close or permanently inhibit unreviewed secondary paths. Convert the raw/request model into a call-site-specific invariant and fault-injected transaction test that cannot accept assumed acknowledgements as proof. If source/evidence cannot establish a mode, leave charging inhibited and the gate closed; do not fabricate PMIC behavior.

Use only the preserved stock/donor evidence and local isolated worktree. Preserve the conservative thermal latch and separate ATL/Sunwoda data. No tablet access, reboot, probe, insmod, DT deployment, SPMI write or charging change. Successful output must justify SAFELY_BOUNDED for actual adaptation paths; a standalone helper or passing integer model is insufficient.
'''
for name,body in docs.items(): (R/name).write_text(body)
assert len(docs)==14
print('Created all 14 required reports')
