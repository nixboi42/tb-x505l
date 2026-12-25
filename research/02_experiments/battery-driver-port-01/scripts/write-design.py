import collections,hashlib,json,pathlib,re,shutil
R=pathlib.Path(__file__).resolve().parents[1];S=R/'source/stock';C=R/'source/current/home/user/tbx505x/src/msm89x7-linux';B=R.parent/'battery-bringup-02'
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def put(n,t):(R/n).write_text(t.strip()+'\n',encoding='utf-8')
def link(p,line=None):
 p=p.resolve();return '['+p.name+((':'+str(line)) if line else '')+']('+p.as_posix()+((':'+str(line)) if line else '')+')'
def stock(n):return S/'drivers/power/supply/qcom'/n
def lines(p):return len(p.read_text(encoding='utf-8',errors='replace').splitlines())
graphs=load(R/'raw/dependency-graph.json');files=load(R/'raw/source-header-inventory.json');symbols=load(R/'raw/symbol-inventory.json');properties=load(R/'raw/dt-property-map.json');psprops=load(R/'raw/power-supply-property-inventory.json');receipt=load(S/'dependency-retrieval-receipt.json')
snapshot=R/'evidence';snapshot.mkdir(exist_ok=True)
for src,rel in [(B/'dt/x505x/boot/candidate-001.dtb','stock-power.dtb'),(B/'dt/x505x/boot/candidate-001.json','stock-power.json'),(B/'dt/x505x/stock.config','stock.config'),(B/'baseline/current/live.config','live.config'),(B/'baseline/current/live.dts','live.dts'),(B/'APPLICABILITY.md','prior-APPLICABILITY.md'),(B/'BATTERY_ID.md','prior-BATTERY_ID.md'),(B/'raw/VERIFICATION.json','prior-VERIFICATION.json'),(B/'firmware/x505x/vendor/etc/thermal-engine.conf','thermal-engine.conf')]:shutil.copyfile(src,snapshot/rel)
branch=(C/'.git/HEAD').read_text().strip();head=(C/'.git/refs/heads/hw/display-probe-02').read_text().strip()
buildsources=sorted(set(sum([g['build_sources'] for g in graphs.values()],[])));loc=sum(lines(S/p) for p in buildsources)
source_table='\n'.join('| '+g+' | '+link(S/f)+' | '+str(lines(S/f))+' | '+next(x['classification'] for x in files if x['group']==g and x['file']==f)+' |' for g,obj in graphs.items() for f in obj['build_sources'])
header_table='\n'.join('| '+x['group']+' | `'+x['file']+'` | '+x['classification']+' | '+('Yes' if x['current_same_path'] else 'No')+' |' for x in files if x['kind']=='header')
symbol_table='\n'.join('| '+x['group']+' | `'+x['symbol']+'` | '+x['kind']+' | '+x['classification']+' | '+', '.join('`'+h['file']+':'+str(h['line'])+'`' for h in x['stock_providers'])+' | '+', '.join('`'+h['file']+':'+str(h['line'])+'`' for h in x['current_exports'])+' |' for x in symbols)
put('SYMBOL_AND_HEADER_INVENTORY.md',f'''
# Header and symbol inventory

Every driver build source and private/direct header edge is in raw/dependency-graph.json. The lexical inventory records {len(symbols)} SMB5/QG symbol entries (separate per stack), including internal calls, macros and callbacks. It does not pretend to be an ELF undefined-symbol list: preprocessing and a real build must resolve conditional branches, macros and function pointers. UNKNOWN entries are retained rather than assigned guessed providers. References are capped at12 per symbol, while all distinct names remain listed. Source header presence alone is classified PRESENT_API_DIFFERENT pending signature review; reviewed compatible APIs are separately identified in API_COMPATIBILITY.md.

## Headers

| Stack | Header | Classification | Same path in current snapshot? |
| --- | --- | --- | --- |
{header_table}

## Call/macro names and observed providers/exports

Stock/current exports are indexed from actual EXPORT_SYMBOL/EXPORT_SYMBOL_GPL declarations in recovered sources; absence here means not observed in this snapshot, not proof of absent symbols throughout the full kernel. Full stock exports and provider/reference details are in raw/symbol-inventory.json. A definition is not an exported modular provider. Stock-private board globals and pmic-voter linkage need particular attention.

| Stack | Symbol | Kind | Classification | Stock definition candidates | Current exported-provider evidence |
| --- | --- | --- | --- | --- | --- |
{symbol_table}
''')
put('SOURCE_DEPENDENCIES.md',f'''
# Source revisions and dependency closure

Primary classification: **SHARED_FRAMEWORK_PORT_REQUIRED**. SMB5_PORT_MAJOR and QG_PORT_MAJOR are the separate size assessments. This is a completed static design against preserved source, with explicit unknown production/runtime dependencies. No compile-only implementation was created.

Source implementation: [Lenovo-TB-X505X/android_kernel_lenovo_TB-X505X](https://github.com/Lenovo-TB-X505X/android_kernel_lenovo_TB-X505X), branch `{receipt['branch']}`, commit `{receipt['commit']}`; Makefile4.9.122. The exact revisions of every recovered file are pinned by that commit and the dependency-retrieval-receipt.json SHA256 records. **This is RELATED_SOURCE, not proven exact S001149/4.9.205 production source.** No exact production-source revision is claimed. Existing battery01/02 stock DT/profile evidence remains authoritative and was not re-identified.

Current local source: WSL `/home/user/tbx505x/src/msm89x7-linux`, Makefile7.1.3, `{branch}`, recorded HEAD `{head}`. API files were copied read-only from the stopped VHDX to source/current/. That is a frozen working-file snapshot, not proof the checkout is clean or byte-identical to the shipped kernel. Source hashes identify the audited contents. Running configuration comes from prior actual `/proc/config.gz`. No current source or worktree was modified. One previously known smb1360-driver.c symlink could not be created under Windows; its ordinary smb1360.c provider is present and it is unrelated to this port. Extraction diagnostics are retained.

{len(receipt['files'])} source/header/provider files were recovered at the pinned donor commit without retrieval errors. The stock build closure is **{len(buildsources)} distinct C files, {loc:,} lines**, before ADC/USB/revid provider adaptation. Line count describes code volume, not an estimate of patch size. Importing only qpnp-smb5.c and qpnp-qg.c would leave major dependencies unresolved.

| Stack | Build source | Lines | Current dependency classification |
| --- | --- | --- | --- |
{source_table}

The stock Kbuild lists pmic-voter.o in both stacks, and step-chg-jeita/battery objects also serve SMB2/SMB138x. Port shared objects once with explicit module linkage and namespaces. Stock pmic-voter.c has no observed EXPORT_SYMBOL declarations. Its global registries and the_battery/the_chip singletons are not maintainable multi-device ownership models; preserve election/math semantics while giving instances explicit ownership/lifetime.

## Provider boundaries

| Dependency | Donor provider / use | Current7.1.3 status | Design |
| --- | --- | --- | --- |
| PMIC regmap/SPMI | dev_get_regmap + smblib/qg read/write wrappers | PRESENT_COMPATIBLE for reviewed API; parent topology required | Reuse MFD parent regmap; no duplicate bus driver |
| Revision ID | get_revid_data, qpnp-revid.c/header | PRESENT_API_DIFFERENT | qcom_pmic_get(dev), map subtype/rev fields with documented rev4→major correspondence; reject unknown PMI632 revision/errata support |
| ADC | qpnp_get_vadc/qpnp_vadc_read, qpnp-adc-voltage/common | PRESENT_API_DIFFERENT | IIO consumers plus targeted ADC5 raw/30k channel support; retain supplier lookup and raw fault criteria |
| Votables | pmic-voter.c/header, MIN/MAX/SET_ANY callbacks | MISSING_SMALL framework; major integration | Namespaced shared provider, same election results; do not duplicate callbacks or return dummy success |
| Charger power manager | battery.c creates FCC/FV/USB_ICL; parallel handlers | MISSING_MAJOR | Retain required master callbacks initially; prove optional parallel paths unreachable on verified topology |
| Battery-data selector | drivers/of/of_batterydata.c, include/linux/of_batterydata.h | MISSING_SMALL selector; private battery-data ABI | Port only used selector/parser logic into scoped common library; explicit profile phandle and no-match handling |
| QG tables / algorithms | qg-profile-lib, qg-battery-profile, qg-soc, fg-alg | MISSING_MAJOR | Retain stock interpolation, scaling, counters and profile data; preserve units |
| QG persistence | qg-sdam raw parent-regmap accesses | PRESENT_API_DIFFERENT | NVMEM_SPMI_SDAM available; map exact offset/byte order and exclusive ownership |
| QG userspace data consumer | /dev/qg, /dev/qg_battery UAPI | STOCK_PRIVATE / UNKNOWN available algorithm consumer | Required audit for continuously correct SOC/charge counter; no guessed replacement |
| USB board globals | read_otg_id_adc/check_y_cable_status/ycable_need_support/off_mode in phy-msm-usb.c | STOCK_PRIVATE | Device-scoped role/ID/pogo interface; do not drag in Android USB PHY or use P407 to hide dependencies |
| Board thermal UI hooks | THERMAL_CONFIG_FB, lct_* globals/FB notifier in SMB5 | STOCK_PRIVATE, current FB API different | Isolate board policy. Thermal enforcement remains mandatory; do not modify display/GPU or equate dropping notifier with equivalent thermal policy |
| Extcon/IRQ/regulator/workqueue/PM | kernel subsystems | PRESENT_COMPATIBLE base; targeted API/lifetime changes | Reuse infrastructure; audit teardown and delayed work before modularization |

Full dependency edges and all headers/call/export/config names: raw/dependency-graph.json, raw/source-header-inventory.json, raw/symbol-inventory.json, raw/stock-private-externs.json and raw/config-symbol-inventory.json, with readable SYMBOL_AND_HEADER_INVENTORY.md. Generic transitive kernel headers are subsystem dependencies, not copied port files. A compiler/linker closure remains a later build gate; this lexical graph records uncertainty explicitly.
''')
put('DEPENDENCY_GRAPH.md','''
# Dependency graph

```mermaid
flowchart TD
  SMB[SMB5 platform driver] --> LIB[smb5-lib and register definitions]
  LIB --> BM[battery manager and step-chg-jeita]
  LIB --> FLASH[storm-watch and schgm-flash]
  SMB --> BASE[SPMI parent regmap / IRQ / regulator / extcon]
  BM --> V[Votable framework]
  LIB --> V
  QG[QG platform driver] --> U[qg-util / qg-soc / qg-sdam]
  QG --> FG[fg-alg / profile tables / interpolation]
  QG --> V
  FG --> P[Battery-data selection / both profiles]
  BM --> P
  QG --> ADC[IIO adapter / battery ID / supplier temperature]
  SMB --> ADC
  U --> NV[SDAM persistence adapter]
  QG --> USER[QG userspace UAPI consumer: unresolved]
  SMB --> BOARD[USB/pogo and OEM thermal policy adapters]
```

The diagram summarizes the implementation boundaries. raw/dependency-graph.json contains the complete driver Kbuild/direct-private-header graph separately for SMB5 and QG; standard kernel headers terminate in their existing subsystem, rather than becoming new imported drivers. SOURCE_DEPENDENCIES.md classifies each boundary and SYMBOL_AND_HEADER_INVENTORY.md lists every recorded header and symbol. Conditional features remain in the graph until their configuration and topology prove them unnecessary. An optional label is not permission to replace a safety callback with a stub.
''')
put('SMB5_ARCHITECTURE.md','''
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
''')
put('QG_ARCHITECTURE.md','''
# QG architecture and reporting contract

QG_PORT_MAJOR. qpnp-qg.c registers a `bms` power_supply, a `/dev/qg` data channel and IRQ/work state. qg-util implements measurements, qg-soc scales SOC, qg-sdam handles persisted state, qg-battery-profile/profile-lib handle tables and `/dev/qg_battery` interpolation ioctls, and fg-alg provides cycle/capacity-learning/time-to-full helpers. This is not a PMI8994 SRAM fuel-gauge driver: its relevant persistence is SDAM, not an interchangeable older SRAM profile API.

| Exposed value | Donor path | Minimum correct integration |
| --- | --- | --- |
| Voltage NOW | qg_get_battery_voltage / QG voltage registers | Preserve raw scaling/unit and validity; parent regmap, correct peripheral/revision |
| Current NOW | qg_get_battery_current, signed16-bit burst average | Preserve sign and UA conversion; it sets/releases BURST_AVG_HOLD_FOR_READ, so even this getter writes hardware |
| Capacity | qg_get_battery_capacity, msoc/maint_soc/charge_full | Valid profile + initial OCV/SDAM + continuously updated SOC data; missing/debug fallback50% must not be claimed as measured capacity |
| Temperature | qg_get_battery_temp→VADC_BAT_THERM_PU1=0x2a | 30k pull-up, selected supplier LUT, raw NTC fault checks; not die/charger temperature and not a generic100k thermistor map |
| Presence | QG status helper plus SMB5 BATIF PRESENT | Coherent battery presence on the public battery owner; stock qg_psy_props does not itself advertise PRESENT |
| Charge counter | process_udata_work receives QG_CHARGE_COUNTER | Meaningful continuous userspace data consumer required; initialized/stale0 is not proof |
| Charge full/design | qg_get_nominal_capacity, capacity-learning helpers | FCC table interpretation and learned state; profile-name4850 is not a substitute for table interpolation |
| Cycle count | fg-alg cycle buckets, QG store/restore callbacks | SDAM bytes/layout and valid state; standard CYCLE_COUNT exists, vendor CYCLE_COUNTS string does not |
| OCV/ESR/SOH/TTF | SDAM/profile math and userspace/cap-learning helpers | Advertise only valid supported standard values; vendor ESR/SOH interface is private, with explicit unknown initial values |

`process_udata_work` accepts batt_soc/cc_soc/sys_soc/full_soc, charge counter and ESR from writes to /dev/qg, then scales and persists SOC. The profile char device serves lookup ioctls to userspace. No matching functional SOC/charge-counter userspace implementation was recovered. A filename search of the already recovered vendor image did not identify a qg-named service; that does not prove it is absent or that kernel source is sufficient. Identity/firmware recovery was not repeated. This is **STOCK_PRIVATE / UNKNOWN**, a gate for complete battery reporting. Do not invent a SOC algorithm or present boot-derived/stale SOC as validated ongoing capacity.

Normal QG probe runs qg_alg_init→parse→qg_hw_init→profile setup→char registration→SDAM init→SOC/counter restore→power-supply/IRQ registration→post-init. qg_hw_init, SOC monotonic writes, SDAM stores, current hold/release and qg_notify_charger all have side effects. qg_notify_charger changes charger voltage/FCC/debug status through private properties, so QG must be independently inhibited from charger control in any observation stage. A no-charge SMB5 does not automatically make stock QG passive.

For `/sys/class/power_supply/battery/`, keep one owner: SMB5 battery facade consumes QG measurements through a typed bridge. A future QG-only measurement facade can expose only validated voltage/temp/presence and an appropriate read-only status; it must not claim full capacity/current/counter semantics until their measurement/data prerequisites work. Full minimum reporting requires valid voltage/current/temp/presence/profile/SOC, honest status/health, supplier-correct thermistor conversion, safe absent-pack/error behavior and notifications; charge-counter/cycle entries require additional valid state. Unsupported/stale values should return ENODATA or be unadvertised, rather than donor fake50% or fabricated25C values.

SDAM stock offsets:0x46 validity,0x47SOC,0x48temp(2bytes),0x4arbatt(2),0x4cOCV(4),0x50current(4),0x54time(4),0x58cycle buckets(16),0x68learned capacity(2),0x6a/0x6eESR deltas(4),0x72/0x74scale factors(2),0xbcPON_OCV(2). Base0xb100. Current qcom-spmi-sdam exposes peripheral-relative NVMEM offsets including0x40; do not subtract0x40 automatically. Preserve bounds, stored byte order and single ownership. Stock code's host-byte serialization needs explicit little-endian accessors without changing existing bytes; avoid a second provider bound to the same SDAM resource.
''')
api_rows=[
('power_supply_desc','same core callbacks; mutable property array; BMS/vendor enum/type','const property array; standard properties; no BMS/vendor enum members','PRESENT_API_DIFFERENT','Keep callback semantics and checked standard mappings; local typed bridge for private control/status. Do not append59 global enum values.'),
('power_supply_config','.of_node','.fwnode, .drv_data, .attr_grp','PRESENT_API_DIFFERENT','Use .fwnode=dev_fwnode(dev) or of_fwnode_handle(node); keep drv_data and dependencies explicit.'),
('power_supply_register / devm_power_supply_register','(dev,desc,cfg)','same three-argument forms','PRESENT_COMPATIBLE','Adapt config/type/property data, retain error handling; register no writable charger controls during observation.'),
('power_supply_get_property / set_property','same signatures, many private PSP values','same signatures, restricted standard PSP enum','PRESENT_API_DIFFERENT','Use standard values where semantics coincide; typed per-device ops for all private callbacks; no fabricated casts.'),
('power_supply_changed / get_drvdata','same core calls','same core calls','PRESENT_COMPATIBLE','Retain notifications after initialization; cancellation/lifetime audit for asynchronous callers.'),
('get_by_name / power_supply_put','global bms/battery/main naming and cached refs','same API, references need balanced put','PRESENT_API_DIFFERENT','Explicit fwnode association/typed bridge, deferred probe and reference release; one battery owner.'),
('regmap / SPMI','parent regmap; bulk/raw/update/secure writes','same generic APIs and MFD bus regmap','PRESENT_COMPATIBLE','Reuse parent; verify USID2/base/width/secure-unlock and negative-current byte order; prohibit unintended writes in observer.'),
('PMIC revid','get_revid_data(phandle), pmic_subtype/rev4...','qcom_pmic_get(dev), subtype/major/minor/rev2/fab_id','PRESENT_API_DIFFERENT','Use include/soc/qcom/qcom-spmi-pmic.h; audit errata-field mapping and rejected revisions.'),
('devm_request_threaded_irq','name lookup via OF children; NULL primary, threaded handlers','same API / IRQ domains','PRESENT_COMPATIBLE','Exact name/tuple/trigger/wake mapping, threaded context; new disabled observer must not run changing status handlers.'),
('ADC/IIO','qpnp_get_vadc, qpnp_vadc_result(raw+physical), channel enums','devm_iio_channel_get/read_channel_processed; current ADC5 processed-only','PRESENT_API_DIFFERENT','Add bounded raw/30k ADC5 support then a unit-explicit adapter; do not double-scale UV or substitute generic temperature.'),
('nvmem/SDAM','qg-sdam global raw parent regmap','devm_nvmem_device_get/nvmem_device_read/write, qcom-spmi-sdam provider','PRESENT_API_DIFFERENT','Peripheral-relative offsets, exact layout/endianness, no duplicated owner; defer until provider and size verified.'),
('thermal','SYSTEM_TEMP_LEVEL vendor property + FB/call policy; #cooling-cells','thermal_cooling_device_ops + explicit registration / existing thermal subsystem','PRESENT_API_DIFFERENT','Map levels exactly to existing vote callback; #cooling-cells alone does not register cooling. Preserve external policy and never drop active limits on display events.'),
('extcon','devm allocate/register + sync USB/USB_HOST notifications','same APIs declared in extcon-provider.h','PRESENT_API_DIFFERENT','Include provider header; one extcon/role owner; retain orientation/state gating appropriate to actual connector.'),
('USB role / Type-C','vendor power_supply TYPEC/PD/DP_DM, USB PHY globals','usb_role_switch/typec/TCPM infrastructure','PRESENT_API_DIFFERENT','Device-scoped adapter for actual board connector/pogo/ID routing; no duplicate VBUS or enabling PD/HVDCP.'),
('regulators','devm_regulator_register(dev,desc,cfg)','same three arguments','PRESENT_COMPATIBLE','Keep supplied device/OF/fwnode config, constraints and regulator references; non-devm old register form would need separate audit if introduced.'),
('GPIO','of_get_named_gpio/integer GPIO/private USB globals','legacy access still available; preferred descriptor APIs','PRESENT_API_DIFFERENT','Explicit migration for singular qcom,...-gpio names and active flags; descriptor retrieval must honor actual legacy property or documented binding rename.'),
('workqueues','INIT_WORK/DELAYED_WORK, schedule/cancel','same base APIs','PRESENT_COMPATIBLE','Cancel every work/timer and unregister notifier before freeing state; no stub callbacks; fix donor incomplete unwind.'),
('alarmtimer','enum alarmtimer_restart callback returns ALARMTIMER_NORESTART','void callback(struct alarm *,ktime_t)','PRESENT_API_DIFFERENT','Convert callback signature/returns and explicit rearming; keep atomic callback non-sleeping and election work deferred.'),
('wakeup_source','wakeup_source_register(name)','wakeup_source_register(dev,name)','PRESENT_API_DIFFERENT','Pass owning device, balance registration/pm_stay_awake/relax, preserve deferred work wake intervals.'),
('pm_runtime / system PM','no direct runtime-PM calls in selected core; suspend/noirq/shutdown perform QG/SMB work','PM runtime infrastructure and dev_pm_ops available','PRESENT_COMPATIBLE','Do not invent runtime suspend policy or IO in atomic/noirq context; audit system callbacks and all writes under inhibit/observation modes.'),
('class_create / platform remove','class_create(THIS_MODULE,name); remove returns int','class_create(name); platform remove returns void','PRESENT_API_DIFFERENT','Change signatures and error unwinds; maintain char-device teardown ordering.'),
('string/sysfs/module plumbing','strlcpy; stock private globals often lack exports; THERMAL_CONFIG_FB','strscpy; module symbol/namespaces and current fb notifications differ','PRESENT_API_DIFFERENT','Use bounds-correct string helper; explicit namespace exports; isolate UI hooks and fix uninitialized thermalcall return.'),
('Profile selector/LUT','of_batterydata_get_best_profile + QG table ioctl/interpolation','no equivalent current private parser','MISSING_MAJOR','Import used selection/math intact behind per-device immutable profile state; validate dimensions/signed legends/null results; retain exact data.'),
]
api_table='\n'.join('| '+' | '.join(x)+' |' for x in api_rows)
missingrows='\n'.join('| `'+p['symbol']+'` | '+('PRESENT_API_DIFFERENT (standard entry exists)' if p['current_header_present'] else 'STOCK_PRIVATE / absent')+' | '+', '.join('`'+h['file'].split('/')[-1]+':'+str(h['line'])+'`' for h in p['references'][:4])+' |' for p in psprops)
put('API_COMPATIBILITY.md',f'''
# API compatibility against the preserved7.1.3 source

Current headers and providers were read from the local7.1.3 tree, not guessed from generic upstream version numbers. Exact shipped-source equivalence remains unproven. The key header evidence is include/linux/power_supply.h, alarmtimer.h, pm_wakeup.h, device/class.h, platform_device.h, regulator/driver.h, iio/consumer.h, nvmem-consumer.h, extcon-provider.h, thermal.h and include/soc/qcom/qcom-spmi-pmic.h under source/current/.

| API | Donor form | Current form | Classification | Required adaptation |
| --- | --- | --- | --- | --- |
{api_table}

**86 distinct power_supply property tokens are used by selected stack C files;59 are absent from the current power_supply.h.** Core get/set callbacks being recognizable does not make these property semantics compatible. Per-device typed operations should carry profile readiness/ID, recharge/SW-JEITA state, disable reasons, detection state and thermal levels internally; expose standard units/attributes where they mean the same thing. Existing power_supply extensions do not make arbitrary out-of-range vendor enum IDs safe. No full core header/sysfs replacement is proposed.

## Every referenced power_supply property

| Property | Current7.1.3 status | Sample donor references (all in JSON) |
| --- | --- | --- |
{missingrows}

Full refs are in raw/power-supply-property-inventory.json; sources defining private enums are preserved. Standard entry existence is not semantic equivalence: check signed current direction, TEMP deciC, USB type/capability, charge status and representable ranges. Current IIO ADC5 processed bat-ID looks like an IIO_TEMP label but returns voltage; use provider-specific unit proof. Stock unit conversions must be explicit and overflow-checked, not prematurely rewritten into new charging values.
''')
put('KCONFIG_KBUILD.md','''
# Proposed Kconfig and Kbuild

Design only; no Kconfig/Makefile was edited. Prefer CONFIG_CHARGER_QCOM_SMB5 and CONFIG_BATTERY_QCOM_QG as separate user symbols, plus a hidden CONFIG_QCOM_SMB5_QG_COMMON for namespaced vote/profile/typed-link support. Defaults are n. Source conditional inventory and captured enablement are in raw/config-symbol-inventory.json; generic architecture conditionals are not additional subsystems to enable.

| Proposed symbol | Prerequisites / object plan |
| --- | --- |
| QCOM_SMB5_QG_COMMON (tristate, hidden) | POWER_SUPPLY, OF, MFD_SPMI_PMIC, REGMAP_SPMI; qcom-smb5-qg-common.o composite of namespaced pmic-voter + used profile selector + typed peer/profile state |
| CHARGER_QCOM_SMB5 (tristate, defaultn) | above plus SPMI, REGULATOR, IIO, GPIOLIB, EXTCON, THERMAL, PM; select common only; qcom-smb5.o = qpnp-smb5 + smb5-lib + battery + step-chg-jeita + storm-watch + schgm-flash |
| BATTERY_QCOM_QG (tristate, defaultn) | common, SPMI/IIO, NVMEM + NVMEM_SPMI_SDAM for persistence backend, PM, RTC_CLASS for existing alarmtimer support; qcom-qg.o = qpnp-qg + qg-util + qg-soc + qg-sdam adapter + qg-battery-profile + qg-profile-lib + fg-alg |
| ADC5 raw/30k extension | Uses existing QCOM_SPMI_ADC5/QCOM_VADC_COMMON; no second VADC driver or new force-conversion interface |

SPMI, REGMAP_SPMI, POWER_SUPPLY, MFD_SPMI_PMIC, REGULATOR, GPIOLIB, PM, RTC_CLASS, IIO, EXTCON, THERMAL and NVMEM are already enabled in captured config; NVMEM_SPMI_SDAM=y. No new TYPEC/PD, QNOVO, SMB1355/I2C charger, Android wakelock framework or FB/display option is selected. USB_ROLE_SWITCH=y exists but current routing must still be designed. ADC_TM5 is disabled and no dependency on it is silently added; if future platform thermal monitoring needs it, that becomes a separate reviewed prerequisite. ALARMTIMER is not an invented config enable: use the actual source/build dependencies and RTC_CLASS support.

The Makefile blueprint is composite modules above, not repeating pmic-voter.o in both modules. Donor voter and USB globals have no observed module exports. Common cross-module functions require explicit namespaced EXPORT_SYMBOL_GPL declarations, MODULE_LICENSE and imports after callback ownership is defined; module builds must pass modpost. The voter header declares is_client_vote_enabled(_locked), get_client_vote(_locked), get_effective_result(_locked), get_effective_client(_locked), vote, rerun_election, find/create/destroy_votable, lock/unlock_votable. Export only cross-module APIs actually retained, not every internal function. QG-local helpers remain linked inside qcom-qg.o; SMB-specific battery/JEITA/flash helpers inside qcom-smb5.o. Profile/link APIs belong to common. Never make P407 the compile option merely to bypass unresolved Lenovo board code.

Module and built-in configurations both need verification because original stock was predominantly built-in and globals/singletons hid linkage assumptions. Keep COMMON tristate propagation valid (selected provider >= consumer linkage strength). Prefer depends-on existing frameworks; select only the private common library, not unrelated subsystems. Reuse current symbols rather than retaining downstream QPNP_* names as misleading enable aliases.

Compile gate after isolated implementation: use an identified clean source revision/config and matching arm64 toolchain in a new worktree; build objects and relevant modules with W=1 plus normal modpost, and an integrated built-in link where appropriate. Require zero implicit declarations, unresolved/duplicate symbols, callback-type errors, private enum misuse or narrowing/sign warnings for cells/profile values. Static-analysis/unit checks must cover selector/LUT/math/vote/failure modes, not merely duplicate implementation. Record config diff, build logs, compiler version, vermagic/module dependencies/symbols and SHA256. A compile succeeds only after actual output; there are no claimed module results in this task.
''')
dtrows=[]
for p in properties:
 v=p['raw'];b=bytes.fromhex(v['hex']);val='`'+(v['value'] or 'boolean present')+'`'
 if len(b)>80:val=f'{len(b)}bytes; SHA256 `{hashlib.sha256(b).hexdigest()}`'
 hits=', '.join('`'+h['file'].split('/')[-1]+':'+str(h['line'])+' '+h['function']+'`' for h in p['consumers'])
 consume=hits or p['implicit_consumer'] or 'No consumer established in related source'
 if hits and p['implicit_consumer']:consume+='; '+p['implicit_consumer']
 dtrows.append('| `'+p['path']+'` / `'+p['property']+'` | '+val+' | '+p['classification']+' | '+consume+' |')
defaults=load(R/'raw/absent-dt-defaults.json');defaulttable='\n'.join('| `'+p['property']+'` | `'+p['file'].split('/')[-1]+':'+str(p['line'])+'` | DRIVER_DEFAULTED; exact DT absent |' for p in defaults)
put('DT_PROPERTY_MAP.md',f'''
# Exact stock DT property consumption

The input is preserved battery02 X505X boot candidate001, identical to matched X505L. **{len(properties)} property instances** cover every selected SMB5 node/child, QG/SDAM child and battery-data/profile/LUT node. Full raw hex and all literal consumer candidates/line numbers are in raw/dt-property-map.json; long arrays below are byte-hashed. Node/LUT names are matched by QG table descriptors, and reg/IRQ/class properties also have driver-core consumers. Literal references include parser/helper/conditional candidates, not a claim each branch executes on this board. Related4.9.122 source is not identical production-source proof.

Classification uses REQUIRED/OPTIONAL/STOCK_UNUSED plus independent SAFETY_CRITICAL tags. OPTIONAL describes donor fallback support, never permission to omit validated board safety values. For this port, FV/FCC/USBICL/thermal/profiles/ID/JEITA become required enable prerequisites. DRIVER_DEFAULTED properties absent from exact DT are listed separately; source default values are not automatically classified exact stock defaults.

`qcom,qg-vadc` is consumed indirectly by qpnp_get_vadc(dev,"qg") constructing a property name. Battery-data phandles exist in exact DT but QG/JEITA/SMB source uses global name search in places; replace with explicit per-device references and shared selection, not another global lookup. `qcom,battery-beta`, `qcom,battery-therm-kohm`, and `qcom,fg-cc-cv-threshold-uv` have no established literal consumer in the recovered path. Marking them STOCK_UNUSED is source-scoped: retain exact cells and resolve semantics before enablement. Temperature is actually selected via supplier-specific ADC tables; do not invent a beta formula to replace them.

No numeric phandle will be copied. Parent/child resources, pin polarity, exact named IRQ USID/peripheral/number/trigger tuples and supply links must map to current binding/IRQ domains. `#cooling-cells` does not by itself instantiate a thermal cooling device; the source exposes thermal state through a private power_supply interface. A new binding/cooling implementation must document the precise mapping. SMB5 fixed register constants do not validate the full child `reg` span; the port must check region ownership. QG/SDAM read child base/peripheral type, including0x4800/0xb100.

| Exact node / property | Encoded value | Classification | Donor consumer / target adaptation boundary |
| --- | --- | --- | --- |
{chr(10).join(dtrows)}

## Absent optional properties and source defaults requiring audit

Repeated rows distinguish parser sites. Full nearby source fallback assignments are in raw/absent-dt-defaults.json. No unverified default is adopted by this design. Important cases include watchdog bark64s in related code, absent termination low threshold, connector mode read from hardware, optional step ranges and QG sampling/OCV/capacity-learning settings. The charging safety timer override is not recovered from exact DT; timer behavior remains unresolved rather than invented.

| Absent property | Parser source | Classification |
| --- | --- | --- |
{defaulttable}
''')
put('PROFILE_INTEGRATION.md','''
# Both supplier profiles and measurement integration

Keep ATL_4850mAH_FG_averaged_MasterSlave_Jan3th2019 and LWN_Sunwoda_4850mAH_FG_averaged_MasterSlave_Jan3th2019 as distinct immutable profiles. Both names encode4850mAh; FCC tables are temperature-dependent and are not replaced by a constant4850. Max-voltage cell0x432380=4400000uv, fastchg0x7d0=2000ma, CC/CV cell0x42fc70=4390000uv; preserve every original cell/table and profile version100. Unknown literal CC/CV consumer must be resolved rather than discarded or used to invent a new register setting.

ID path: exact stock channel0x4b,1875mV reference and100k pull-up, related QG VADC_BAT_ID_PU2. Current ADC5/IIO provides processedUV despite the in_temp label; prior ~56kOhm supports ATL but manufacturer remains UNKNOWN. Use IIO processed voltage only after unit/channel proof. Retain donor integer math: uv/1000 truncation; denominator=(1875000/mV)-1000; rounded100000000/denominator ohm; ohm/1000 for selection. The selector uses abs(nominal-measured)<=floor(nominal*15/100) and closest in-range profile: ATL56→integer48–64kohm, Sunwoda21→18–24. Exact tolerance cells are confirmed; implementation boundaries are related-source evidence. Do not replace this with ideal floating±15% endpoints. Handle0/open/invalid/missing-ID and ties explicitly, with no out-of-range nearest profile.

Both charger and gauge must use one selected profile object linked by the explicit validated battery-data reference. Avoid separate global searches/racing selection. No profile/no valid ID/invalid LUT/invalid temperature => **NO_CHARGER_ENABLE** and truthful missing data. Donor of_batterydata selector can returnNULL; call sites must checkNULL as well as ERR_PTR. Do not treat profile_loaded=false plus synthetic50%SOC/25C temperature as successful battery identification. Revalidate on replacement/removal with coherent locks, inhibit and notifications.

Temperature requires separate work from battery ID. qg_get_battery_temp reads VADC_BAT_THERM_PU1=0x2a (30k pull-up), with raw ADC-code>28000 NTC-missing detection and supplier-selected tables in qpnp-adc-common.c: adcmap_batt_therm_pu30_atl/lwn. The donor uses global using_battery=ATL/LWN to select them. Replace that global coupling with the selected per-device profile; port the original interpolation/table behavior. Current ADC5 has processed-only reads and no supported BAT_THERM30k channel entry; merely adding a DT child will not provide it. A narrow provider extension must expose verified raw code and channel conversion/metadata so the selected supplier table and missing-NTC checks retain their actual units. Do not feed it generic104EF100k thermistor temperature, charger temperature or die temperature.

ATL beta3435 versus Sunwoda3380, thermistor10kohm; raw JEITA hard ATL0x3733/0xd93 and Sunwoda0x36b9/0xdbf; soft ATL0x257d/0xfb3 and Sunwoda0x2554/0xfdc. Same source-interpreted soft15/45C and hard0/50C limits have supplier-specific raw codes. Exact JEITA FCC triples0,150,975000 /151,450,2000000 /451,500,2000000 and FV triples0,150,4400000 /151,450,4400000 /451,500,4150000 remain distinct from raw hardware thresholds. Preserve all FCC1/2, v1/2, z1–6 and y1–6 arrays and signed temperature legends, dimensions, row/column order and deci-uV/SOC scales. Validate interpolation/domain behavior with representative endpoints and donor results; do not merge supplier curves or silently rebase table units.

Thermal table semantics are important: donor system_temp_level0 removes the thermal vote, levels1–5 use array indices1–5 (1.5A/1A/0.8A/0.5A/0.2A), and level6 disables charging. Array index0 stores2A as board maximum but is not a2A thermal-vote state. Vendor thermal-engine actions2/4/5 therefore map to1A/0.5A/0.2A. Preserve encoded table and this indexing; a naive six-state cooling table would shift policy. OEM screen-off logic can suppress requests, so driver and external thermal policy equivalence need review before enablement; no display/GPU modifications are part of this task.

Acceptance cases for future implementation: both nominal IDs; accepted boundary integer values and adjacent rejected values; invalid/open/zero ADC; supplier switch on replacement; NULL/error profile; malformed/truncated LUTs; negative temperature cells; raw temperature/JEITA threshold agreement; unit/sign overflow checks; no thermal indexing shift; no enabled charging while a selected profile/temp/IRQ/policy prerequisite is invalid. These are future meaningful tests, not tests or an implementation created in this static task.
''')
put('PORT_MINIMIZATION.md','''
# Minimization decision

Choose **A with bounded infrastructure adapters**: retain the relevant Qualcomm SMB5/QG state machines, register definitions, subtype workarounds, votes, JEITA, fault handling and profile math largely intact, adapting them to current regmap/IIO/NVMEM/power-supply/thermal APIs. OptionB as a fresh small charger controller would require inventing/revalidating charging transitions, detection and safety behavior; it is not selected.

This is a maintainable port of proven mechanisms, not a wholesale downstream kernel transplant. Keep59 absent vendor power-supply properties inside typed device-local interfaces, not a replacement core enum/sysfs ABI. Reuse current SPMI/MFD/revid, IRQs, regulators, workqueues, extcon and SDAM infrastructure. Port only used selector logic and QG interpolation rather than all older fuel-gauge parsers. Keep common voter semantics but add namespace/ownership/export hygiene. Donor master battery manager remains necessary; postpone removing parallel branches until master callbacks and safety elections are proved equivalent.

Optional functionality is deferred by verified capability/topology, not replaced by successful no-op helpers. Stock HVDCP is disabled, parallel SMB1355 hardware is unconfirmed, and generic PM855B/PD branches are not required to support this PMI632 board. Still audit branch effects before excluding any code. PMI632 flash initialization is coupled to normal probe; advanced flash activation may be deferred only after initializer/resource effects are established. Board pogo/USBID/thermal policy is a separate adapter dependency, not a harmless optional branch. Selecting CONFIG_KERNEL_CUSTOM_P407 or forcing ycable_need_support=0 would hide a different product configuration and is rejected.

Source4.9.122 is a candidate implementation, not proven bit-equivalent production4.9.205. Preserve exact stock DT values and bound all paths to the user's exact limits; source defaults/errata and userspace SOC algorithm remain deployment gates. Current source must be identified and copied to a new worktree before implementation; no edits to the permanent display checkout. A buildable observer should have its own narrow no-control contract, not a partially disabled production driver that still runs changing getters/probe callbacks.

## Typed adapter contracts (future interfaces, not implemented stubs)

| Contract | Data / ownership | Rules |
| --- | --- | --- |
| Gauge sample | Per-device validity mask, voltage_uv, signed current_ua, signed temp_decic, present, batt_id_ohm, optional SOC/counter + timestamp | A value is valid only after its real measurement/algorithm input succeeds; no synthetic50%SOC or25C success. Current reads may be write-capable and are excluded from strict observation. |
| Selected profile | Immutable node/table references, full battery-type string, nominal-ID/tolerance, u32 FV/FCC/ICL/JEITA cells, s32 signed termination interpretation, profile version | One selection shared by charger and gauge; preserve original raw cells separately. Keep provider lifetime/reference ownership explicit. |
| Charger state | Input-present/type/capability, charge status/done, health, recharge state, active disable reasons and thermal state | Publish corresponding standard power_supply values; keep vendor-specific state typed/private. Standard CHARGE_TERM_CURRENT needs its standard units, not a raw -170mA cell published as microamps. |
| Profile notification | Selected profile ready/invalid/removal + versioned snapshot | Replaces QG property writes for FV/FCC/debug status. Notification does not itself authorize charger enable; validate limits and retain inhibit until all prerequisites are valid. |
| Control request | Typed thermal-level/input-policy/disable reason, callback into retained Qualcomm vote logic | No arbitrary numeric vendor-property setter or module knob that can raise limits. Coherent single owner for registers, VBUS/role and safety elections. |
| Peer registration | Common per-device link keyed by explicit fwnode/PMIC association; reference-counted callbacks/notifiers | No global name lookup/singleton. Allow software registration before peer readiness so charger→gauge→battery dependencies do not create circular deferred-probe deadlock. Backend control remains inhibited until both ready; detach prevents callbacks before teardown. |

Preserve voter locking/callback context: alarm callbacks only schedule work, IRQ threaded/work contexts may perform sleeping register operations, and peer notifications must not reenter an election while holding an incompatible lock. Define an ownership/lock order during PhaseA and validate removal/late work/peer-absent error paths. This changes interface plumbing and defensive validation, not Qualcomm charge state transitions or profile values.
''')
put('PHASED_PORT_PLAN.md','''
# Phased implementation and deployment gates

The suggested order is adjusted because normal QG and SMB5 probes are not read-only. Every phase below is future work; this task has performed no hardware action.

| Phase | Future implementation / validation | Hardware permission and gate |
| --- | --- | --- |
| A — isolated compile-only framework | New clean worktree; namespace voter/selector/typed peer link; adapt lifecycle APIs; build common and dependency objects, module and built-in linkage | No tablet copy/load/reboot. Pass declarations/type/sign/modpost checks; source/config/toolchain hashes recorded |
| B — measurement contract | Implement ADC5 raw/30k support and supplier conversion; separately audited measurement facade if useful; validate ID/table/invalid-data behavior in host tests | First possible hardware package is framework-only with charger/QG consumers unbound. Existing IIO reads may be used; normal QG current getter writes hold bits and is excluded from a strict observer |
| C — complete QG reporting design/compile | Port QG measurement/state/SDAM math and char ABI; identify functioning userspace SOC/counter consumer; detach/inhibit charger notifications | Normal QG activation is a later write-capable stage. No assertion of correct capacity until ongoing SOC/charge-counter inputs validated; no charging control |
| D — complete SMB5 design/compile | Core registers, master battery callbacks, detection, JEITA/fault/thermal/IRQ paths and board adapters; persistent pre-enable inhibit | No stock smb5_init_hw calls on tablet. Verify every direct/indirect writer and all event/error paths; no passive-probe claim |
| E — exact DT/profile integration, disabled | Separate topology and both profile patches; fwnode/IIO/NVMEM/IRQ/schema mapping; disabled consumers in build artifacts | Compile/schema/LUT/election validation only; do not enable via overlays or copy DT to tablet |
| F — future controlled initialization | Only after independent review and all required gates: write-capable gauge/config probe while charger-enable inhibit is enforced from first control path | Requires future authorization. Prove hardware charger inhibit and state transition ordering; never simply load stock modules with nominal disabled flags |
| G — future controlled charger enable / reporting | Exact4.4V/2A/2A, correct profiles/temperature, validated faults, thermal policy and bounded fallback; supply validation over insertion/removal/temp states | NO_CHARGER_ENABLE until all safety gates pass; release only dedicated validated inhibit, never other fault/thermal votes |

Safest first future hardware deployment: **framework-only, with SMB5/QG DT consumers absent or disabled and no PMIC-control module bound**. It validates packaging/linkage without running unsafe production probe paths. A useful measurement stage follows only with a separately audited observer contract; this task neither creates nor deploys one. Fully functioning battery reporting is later than raw voltage observation, and compile success alone cannot promote a stage.

No current permanent source/display module change is required for this design. The design does not promise a quick QG-only charging-free probe: current hold/release, SDAM/SOC writes and qg_notify_charger explicitly require intervention/ordering review. Hardware baselines, recovery and measurements belong to a future authorized deployment task.
''')
put('SAFETY_GATE.md','''
# First deployment / charge-enable gate

Current result: **NO_CHARGER_ENABLE**. Static stock values are confirmed; port/runtime behavior has not been implemented or verified.

| Requirement | Existing evidence | Remaining port/hardware acceptance |
| --- | --- | --- |
| FV exact4400000uv | Confirmed DT/profile cell | Decode/sign/width proof, bounded writer paths, verified actual programmed value; warm JEITA lower4150000uv preserved |
| Max FCC2000000ua | Confirmed DT and profile2000ma | No generic3A/subtype/profile/default/user request can exceed board ceiling; election + direct-register path checks |
| Max USBICL2000000ua | Confirmed DT; detection can select lower limits | No HVDCP/Type-C/USB/weak-adapter override exceeds2A; no unconditional2A on an input with lower capability |
| Thermal2A/1.5A/1A/.8A/.5A/.2A | Confirmed cells; donor levels0–6 behavior identified | Exact index mapping, active external policy, thermal disable at6, supplier HW JEITA and die temp; OEM UI policy resolved |
| Both profiles/select tolerance | Confirmed IDs56/21kohm and15% | Donor integer boundaries/null/no-match tested; one profile owner; no forced ATL; physical manufacturer remains UNKNOWN |
| Readable battery temperature | Donor30k supplier tables identified | Current ADC raw/30k support, units and NTC-missing criteria calibrated/validated; no25C synthetic success |
| Readable battery ID | Prior safe live ~56k estimate | Exact channel/reference/pull-up/scaling and failure handling in new consumers; no double scaling |
| Charger/QG IRQ resources | Exact stock tuples/names preserved | Current child/parent IRQ mapping, polarity/wake/thread handling and unplug/fault transitions validated |
| Correct revid/workarounds | Current MFD API exists; silicon revision previously UNKNOWN | Read trustworthy revision via existing infrastructure in authorized stage; map donor revision semantics; reject unsupported revision |
| Signed termination/recharge/watchdog/timer | Confirmed termination0xffffff56/-170ma, QG270ma,4350mV/99SOC; absent timer override | Preserve distinct meanings, signed BE conversion, lower threshold default and related watchdog semantics; resolve exact timer/default behavior |
| No fallback exceeds stock limits | Donor contains generic3A/DT-default paths | Require valid limits/profile/temp before writes; all notifications/votes/callbacks/userspace writes bounded; invalid data keeps inhibit |
| Truthful SOC/counter | Kernel userspace data channel identified | Working algorithm consumer/runtime data validation; omit unavailable/stale attributes rather than fake50%SOC or0counter |
| No accidental probe side effects | Normal probes/getters proven write-capable | Distinct observation contract, pre-write inhibit, error unwind, IRQ/work/suspend/shutdown audit |

Unknown safety-critical default/temperature/profile/resource/policy => NO_CHARGER_ENABLE. Stock source4.9.122 and exact shipped source/runtime mismatch are not waived by DT equality. Safe basic charging requires complete protection behavior, not only top-level voltage/current constants. Observational/package-only phases do not authorize active charger initialization. No check above was claimed passed through a hardware test in this task.
''')
put('PATCH_SERIES.md','''
# Proposed logical series (design only)

No patch files were applied or generated as an implementation. This split keeps infrastructure, policy boundaries, drivers and DT/profile changes separately reviewable:

1. `0001-power-supply-qcom-add-smb5-qg-common-support.patch` — namespaced stock voter elections, used profile selector, explicit device peer/profile ownership and typed private data/control; current lifecycle APIs and module exports.
2. `0002-iio-adc-qcom-add-required-battery-raw-and-30k-support.patch` — narrowly scoped ADC5 provider capability and supplier conversion contract, retaining fault raw-code semantics; no forced modes or global battery supplier state.
3. `0003-power-supply-qcom-add-pmi632-smb5.patch` — SMB5/lib/master battery/JEITA/storm/required flash integration; current revid/IRQ/regulator/extcon/thermal and board routing adapters, validated limits and charge-enable gating. Large driver adaptation can be split further into import versus API/error-handling patches.
4. `0004-power-supply-qcom-add-qg-support.patch` — QG/SDAM/profile/interpolation/fg-alg adapters and standard reporting; separate optional observer contract from write-capable production path. UAPI/algorithm consumer prerequisites explicitly documented.
5. `0005-dt-bindings-power-supply-document-pmi632-smb5-qg.patch` — current typed resources/legacy property mapping, supplies/IO channels, immutable profiles and safety requirements; no invented fallback defaults.
6. `0006-arm64-dts-qcom-add-disabled-pmi632-charger-qg-nodes.patch` — exact resources/IRQ names with target labels, revid/IIO/NVMEM association; consumers disabled.
7. `0007-arm64-dts-lenovo-tbx505x-add-both-battery-profiles.patch` — both exact profiles/full LUTs,15%ID selector metadata and validated stock limits; no forced supplier/no enablement.

Driver logic remains separate from all profile-value additions. Common support precedes both modules; topology remains disabled through compilation and property/schema audit. Do not combine charger enablement, tuning or display/GPU changes with this series. Any future enablement is its own authorized, gated task.
''')
put('IMPLEMENTATION_STATUS.md',f'''
# Implementation and build status

This task completed static source/dependency/API/property/profile and phased design. **No compile-only port or new kernel worktree was created.** The request permits an initial implementation but does not require it; the audit found major shared/private dependencies, write-capable probes, missing current temperature support and an unresolved SOC userspace consumer. A two-file copy or unresolved-symbol stubs would not meet the requested gate.

No source/config/DT changes were made to current permanent source, no kernel objects/modules were built, and there are no build logs, module metadata, vermagic or module SHA256 results to claim. Evidence/source SHA256 hashes identify inputs only. Source files under outputs are copied audit material, not an executable port. No tablet connection, reboot, insmod, DT deployment, SPMI write, charging/current/voltage operation, forced profile or display/GPU change was performed.

The recorded local source HEAD is `{head}` with branch `hw/display-probe-02`; corresponding clean checkout, worktree status, exact shipped source/config/toolchain equivalence and build environment need to be established before PhaseA implementation. Starting a source worktree belongs to that implementation step, rather than editing this copied snapshot or the display checkout in place.
''')
put('NEXT_ACTION.md','''
# One recommended next action

Implement and compile **PhaseA common support only** in a new worktree based on the identified7.1.3 source: namespaced voter elections, the used multi-profile selector and typed charger/QG peer interfaces, with module/built-in linkage checks. Keep SMB5/QG consumers unbound/disabled and perform no tablet deployment. This reduces the proven shared-framework blocker before importing either full write-capable driver. Temperature/UAPI/policy/default gaps remain explicit gates for subsequent phases.
''')
put('00-SUMMARY.md',f'''
# PMI632 SMB5/QG static port design

Primary result: **SHARED_FRAMEWORK_PORT_REQUIRED**. Separate size assessments: **SMB5_PORT_MAJOR**, **QG_PORT_MAJOR**. A largely intact Qualcomm implementation with narrow current-subsystem adapters is preferred over a new charger algorithm.

Donor implementation: `{receipt['repo']}`, branch `{receipt['branch']}`, commit `{receipt['commit']}`, version4.9.122. It is related source, not established exact S001149/4.9.205 production source. Local target snapshot: Makefile7.1.3, hw/display-probe-02 HEAD `{head}`, also not proven byte-exact shipped source. Prior battery01/02 exact stock/profile/variant conclusions were reused without repeating identification.

Audited closure: {len(buildsources)} distinct driver/library C files ({loc:,}lines), {len(receipt['files'])} preserved donor source/header/provider files, separate SMB5/QG graphs and all recorded private/direct headers, symbol/export/config dependencies. Major dependencies are master battery/votable policy, the private power-supply ABI, supplier-aware ADC, QG table/SOC/persistence/UAPI, USB/pogo and OEM thermal bridges. Current SPMI/MFD/regmap/IRQ/regulator/workqueue/PM/IIO/extcon/thermal/NVMEM infrastructure exists; it does not replace those missing mechanisms.

Key compatibility findings:

-59 of86 used power_supply property names are absent from current header; BMS type and of_node config field differ. Keep private semantics in scoped typed interfaces, not a replacement kernel enum.
-Current alarm callbacks returnvoid rather than alarmtimer_restart; wakeup_source_register takesdev+name; class_create dropsmodule parameter; platform remove returnsvoid; strlcpy/legacy framebuffer hooks differ.
-Current ADC5 is processed-only and lacks the donor battery thermistor30k channel. Supplier-specific original LUT/raw NTC checks are required; bat-ID remains explicit0x4b/100k/1875mV, and ~56kohm does not independently identify manufacturer.
-QG registers bms, while SMB5 owns battery. Stock QG receives SOC/charge-counter data through userspace; a working consumer was not recovered. A compiled kernel alone cannot claim complete battery reporting.
-SMB5 probe explicitly enables charging in hw init; QG init/persistence/current getter and notifications also write. There is no established read-only production probe. **NO_CHARGER_ENABLE**.

Every selected SMB5/QG/SDAM/profile property ({len(properties)}instances) is mapped with raw encoding, source line/function or indirect-core consumer. Both ATL4850/Sunwoda4850 profiles,56/21kohm IDs and15%tolerance remain separate. Integer selection, invalid-profile handling, 30k thermistor tables, JEITA raw codes/ranges, signed termination and SDAM byte layout must survive adaptation. Thermal levels must retain stock indexing:0no thermal vote,1–5array indices1–5,6charge disable.

Safest first future hardware deployment: framework-only with SMB5/QG consumers absent/disabled and no control driver bound; a separate audited observer may follow. Full production probes are later write-capable stages with validated inhibit/order/protection behavior. Proposed seven-part series separates common support, ADC, SMB5, QG, bindings, disabled topology and both profiles.

**No initial port/worktree/build was created. No module compile result/hash is claimed. No hardware or permanent source/display/GPU change occurred.** All changes are local evidence/design files. One next action: implement and compile PhaseA common support in a new isolated worktree, without deployment.

Reports: SOURCE_DEPENDENCIES.md, DEPENDENCY_GRAPH.md, SYMBOL_AND_HEADER_INVENTORY.md, SMB5_ARCHITECTURE.md, QG_ARCHITECTURE.md, API_COMPATIBILITY.md, KCONFIG_KBUILD.md, DT_PROPERTY_MAP.md, PROFILE_INTEGRATION.md, PORT_MINIMIZATION.md, PHASED_PORT_PLAN.md, SAFETY_GATE.md, PATCH_SERIES.md, IMPLEMENTATION_STATUS.md and NEXT_ACTION.md. Full machine-readable inventories/provenance are under raw/, source/, evidence/; verification and manifest are generated separately.
''')
# Correct ordinary Markdown list markers in summary while keeping technical spelling untouched.
p=R/'00-SUMMARY.md';p.write_text(p.read_text(encoding='utf-8').replace('\n-59','\n- 59').replace('\n-Current','\n- Current').replace('\n-QG','\n- QG').replace('\n-SMB5','\n- SMB5'),encoding='utf-8')
for p in R.glob('*.md'):
 t=p.read_text(encoding='utf-8')
 for a,b in [(f'{loc:,}lines',f'{loc:,} lines'),('7.1.3 source','7.1.3 source'),('version4.9.122','version 4.9.122'),('Makefile4.9.122','Makefile 4.9.122'),('Makefile7.1.3','Makefile 7.1.3'),('current7.1.3','current 7.1.3'),('Current7.1.3','Current 7.1.3'),('preserved7.1.3','preserved 7.1.3'),('identified7.1.3','identified 7.1.3'),('local7.1.3','local 7.1.3'),('of86','of 86'),('source4.9.122','source 4.9.122'),('returnvoid','return void'),('takesdev+name','takes dev + name'),('dropsmodule','drops module'),('PhaseA','Phase A'),('59 absent','59 absent'),('192instances','192 instances'),('15%tolerance','15% tolerance'),('Both ATL4850/Sunwoda4850 profiles,56/21kohm IDs','Both ATL 4850 / Sunwoda 4850 profiles, 56 / 21 kΩ IDs'),('0no thermal vote,1–5array indices1–5,6charge disable','0: no thermal vote; 1–5: array indices 1–5; 6: charge disable')]:t=t.replace(a,b)
 p.write_text(t,encoding='utf-8')
print(json.dumps({'classification':'SHARED_FRAMEWORK_PORT_REQUIRED','driver_lines':loc,'distinct_driver_sources':len(buildsources),'DT_property_instances':len(properties),'reports':len(list(R.glob('*.md')))},indent=2))
