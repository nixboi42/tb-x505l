# 34 runtime transition classes audited

All 23 minimum requested transitions are included, with separate plug/unplug/pogo/enable/disable cases and 11 adjacent ownership changes. Count is distinct policy transition classes, not IRQlines. Callback/source registrations are preserved in queries/callbacks.txt and reverse graph. Every row lists trigger/callback, votes, setter/raweffects and closure gap. **No row has a proved production final guard/revalidation transaction.** Proposed closure for every row is revoke permission ->proved inhibit ->resolve bounded policy ->program primary/peer/mode ->uncached verify ->conditionallyenable; unknown state errors retain inhibit/UNKNOWN physical status.

| Transition | Trigger / IRQ / work | Votes modified | Setters / raw writes | Missing final revalidation / clamp |
| --- | --- | --- | --- | --- |
| Cable unplug | usb_plugin_irq_handler ->smblib_usb_plugin_locked /smblib_uusb_removal; typec_src_removal | USB/PD/DCP/SW_ICL/JEITA/PL votes removed or reset | float/AICL/frequency/STAT restore; election ->main setters | Oldfloat_cfg/default AICL; removed vote exposesolder/higher request |
| Cable plug | usb_plugin_irq_handler ->smblib_usb_plugin_locked | attach/PL_DELAY/SW_ICL | AICL thresholds, freq, notifications, rerunAPSD | No universal inhibit/readback |
| SDP | update_sw_icl_max /smblib_handle_sdp_enumeration_done /USBPHY power property | SW_ICL_MAX/USB_PSY | set_sdp_current mode bits; suspend clear | Numeric ICL can remain old |
| CDP | smblib_handle_apsd_done ->update_sw_icl_max | SW_ICL_MAX1.5 A | main ICL ->mode/AICL | No final board transaction |
| DCP | same | DCP/SW_ICL2Aselectedstock | main ICL ->mode/AICL | 3 AHWceilingstillexists |
| APSD completion/rerun | usb_source_change_irq_handler /smblib_rerun_apsd | USB classification/SW_ICL | CMD_APSD; type update ->ICL | Autonomous selection not verified |
| AICL completion/ICL change | icl_change_irq_handler ->smblib_icl_change_work; battery status_change_work | PL_ENABLE_INDIRECT/PL_DISABLE | split_settled ->main/peer ICL | Settled observation not ceiling proof |
| HVDCP/QC authentication/adaptive | smblib_handle_hvdcp_* /smblib_hvdcp_adaptive_voltage_change /smblib_dp_dm | QC/SW_ICL; pulseICL_DOWN | CMD_HVDCP/frequency/adapterallow | Stock disabled butsharedentrypointsneedguard |
| Pogo insertion | APSD GPIO classification /USBPHY ycable work | SW_ICL_MAX1.5 A; THUB2A | ICL override/AICL restart/routing GPIO | Physical shared path UNKNOWN |
| Pogo removal/input switching | same plus VBUS disable/uusb_otg_work | USB type/elections | pogo_path_enable(GPIO130/94) | Ignored GPIO errors; coexistencenotinterlocked |
| Charging disable | batt property/thermal ->CHG_DISABLEcallback | USER/THERMAL/DEFAULT/DEBUG SET_ANY | 0x1042 bit 0 clear; possible USB 0 vote | No physical off ack |
| Charging enable | same orinit_hw | disable votes removed | 0x1042 bit 0 set; USBunsuspend | No unifiedrevalidation |
| Thermal level change | smblib_set_prop_system_temp_level | FCC/CHG_DISABLE | policy callbacks ->limits/enable | Acceptedstrongerlatch required; not integrated |
| JEITA region change | step-chg status_change_work /batt_temp_changed_irq_handler | JEITAFCC/FV/USB; FCCrerun | HW JEITA engine; softrecoverdirectoff/on | Explicit enable election bypass |
| Battery profile selection/switch | step-chg get_config_work /battery property /jeita_update_work | BATT_PROFILE/STEP/JEITA | FV/FCC/JEITA threshold batch writes | No strictmandatoryhandovergeneration |
| System suspend | No SMB5 masterdev_pm_ops; providers/PHYPM can change events | No explicit master freeze/inhibit contract | Outstandingworks/transport/provider behavior | Absent PM hook not proof state unchanged |
| System resume | No master restore hook; PHY provider resume/property notifications | Possible USB/PL/new votes | No verified limit/mode restoration transaction | Firmware/reset/transport state UNKNOWN |
| Watchdog bark/bite | wdog_bark_irq_handler; init_hw WDconfig | status/policy work notification | 0x1643 pet;0x1653 clearsbite-disable | Pet/return not limit verification |
| Charger fault recovery | usbin_uv_irq_handler /usbin_ov_irq_handler /boost_back_work /arb_monitor_work | WEAK_CHARGER/BOOST_BACK/OV/PL votes | AICL threshold/restart/frequency; election | Transport error can leave partial state |
| USB role /OTG source-sink | smblib_vbus_regulator_enable/disable /smblib_uusb_otg_work /typec handlers | OTG/SW_ICL/PD | 0x1140, rolebits, GPIO94/130, STAT | MultipleGPIOowners; OTG enable only logs disable pogo |
| Parallel enable | PL_DISABLEcallback /status_change_work /pl_update_work | PL_DISABLE/PL_ENABLE_INDIRECT/FCC | main+peer ICL/FCC/FVOV; STAT pin | Peer enable before its ICL write |
| Parallel disable/missing | PL_DISABLEcallback /pl_disable_forever_work | PL_HW_ABSENT/ICL_CHANGE | peerINPUT_SUSPEND, splitbacktomaster; autonomous vote removal | No verified physical absence |
| Forced recharge | battRECHARGE_SOCproperty | FORCE_RECHARGEtrue;50ms; false | CHG_DISABLEcallback | Vote/transportfailuresnottransactionallyhandled |
| Termination | chg_state_change_irq_handler; soft JEITA recovery | status change/FCCrerun | 0x1042 rawtoggle on JEITA normal recovery | No FV/FCCreclampatrawenable |
| Battery presence/removal | batt_psy_changed_irq_handler; profile worker presence checks | STEP/JEITAunvotes/profile invalid | PSY notifications; no universalinhibit | Unknown battery/profilemustblockfutureport |
| Vote removal/re-election | vote /rerun_election; unplug/JEITA/user/debug | All MIN/MAX/SET_ANY | Cached result ->callbacks ->main/peer | NULL/-EINVAL/INT_MAX; no rollback |
| Direct main property update | smb5_usb_main_set_prop | None | FCC/FV encoder; ICL mode/suspend | BypassesMINelection |
| Debug force /disable force | pmic-voter force_active_set; target qcom variant | Force override /restore cached election | Directcallbackwithu32force_val | No immutable hard bound |
| Factory/runin /ship | battCHARGING_ENABLED/set_ship_mode; moisturefactorymode | USERUSB/DC; peer disable | GPIO/ship mode/clock; factory detect bits | Mode commands outside consolidated guard |
| Moisture protection/recovery | smblib_moisture_protection_work/alarm | MOISTUREUSB 0 vote on/off | factory detect/water/IRQ control | Release vote canrestoreolderICL |
| Flash activation /torch priority | smb5_mainFLASH_ACTIVE /schgm-flash.c | USB_ICL/FLASH policy | flash boost/priority, freq, AICL | Input/boost coupling needs guard |
| Remove/shutdown/cleanup | smb5_remove /smb5_shutdown /smblib_deinit; peer remove | callbackteardown | BC1.2enable/force 5 V/rolechange/peer disable | No globalverifiedstop; in-flightownershipunclosed |
| FCC stepper /restriction/sysfs split | fcc_stepper_work /restrict_chg_store /slave_pct_store | FCC/PL_DISABLE/re-election | Independent main/peerpropertyupdates | Unvalidated pct and intermediate allocations |
| IRQ/work errors and retry | All writer callers; qcom_vote callback failure | CachecommitsdespitefailedI/O | Partial image; some errors ignored | Same vote may skip retry; need dirty generation |


Framebuffer events are not PM callbacks; accepted conservative thermal design needs no display notifier. No thermal event analysis is repeated here. Source presence of shared Type-C/QC/DC/PM855B branches is not proof they are stock active, and stock disabling does not close direct property/debug/raw interfaces.


Evidence scope: unchanged related Lenovo donor commit `115aa7f0b35f16fda3c7f3b9b08715471849cc25` (4.9.122), preserved exact S001149/4.9.205 DT/config findings from Phase 02, and native Phase-A support/transport at `30570021083af89e2deb4803f2d8d7eff1ca71cd`. Related donor source is not the exact production kernel or a PMI632 silicon specification. Source receipts: [raw/source-receipt.json](raw/source-receipt.json). All line references below refer to preserved raw source. No tablet, SPMI, charger, kernel probe, deployment or production edit occurred. Thermal SAFE_STRONGER_EQUIVALENT is accepted history and was not re-investigated.
