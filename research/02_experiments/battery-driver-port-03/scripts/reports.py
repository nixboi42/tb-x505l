import collections, hashlib, json, pathlib, re, shutil, subprocess
R=pathlib.Path(__file__).resolve().parents[1]
A=R.parent/'battery-driver-port-02'; H=R.parent/'battery-driver-port-01'
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-b-smb5-src')
B=W.parent/'battery-phase-b-smb5-build'
D=H/'source/stock/drivers/power/supply/qcom'
identity=json.loads((R/'raw/worktree-identity.json').read_text())
diag=json.loads((R/'raw/compile-diagnostics.json').read_text())
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()
def report(name,text):
    text=re.sub(r'\b(for|in|with|stock|exact|board|source|current|kernelrelease|Clang|LLD|pahole|module|selects|fallback|table|max|has|than|All|both|the|and|baseline|diagnostic|phandle|GPIO|DT|profile)(?=[0-9])',r'\1 ',text)
    text=re.sub(r',(?=[0-9])',', ',text)
    text=text.replace('|0;', '| 0;').replace('|42,065','| 42,065').replace('and20,759','and 20,759')
    (R/name).write_text(text.strip()+'\n')
def git(*a):return subprocess.check_output(['git','-C',str(W),*a]).decode()
def lines(n):return (D/n).read_text().splitlines()
def refs(n,terms):
    return '; '.join(f'{n}:{i}' for i,l in enumerate(lines(n),1) if any(t in l for t in terms))
assert git('status','--porcelain=v1')==''
for l in (A/'SOURCE_SHA256SUMS').read_text().splitlines():
    digest,rel=l.split('  ',1);assert sha(W/rel)==digest
    dest=R/'source'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(W/rel,dest)
shutil.copyfile(A/'SOURCE_SHA256SUMS',R/'SOURCE_SHA256SUMS')
shutil.copyfile(B/'.config',R/'build/final.config')
shutil.copyfile(B/'Module.symvers',R/'build/accepted.Module.symvers')
shutil.copyfile(A/'build/btf-base-receipt.json',R/'raw/phase-a-btf-base-receipt.json')
for n in ('include/soc/qcom/qcom-spmi-pmic.h','drivers/mfd/qcom-spmi-pmic.c',
          'include/linux/platform_device.h','include/linux/regulator/driver.h','include/linux/device/class.h',
          'include/linux/alarmtimer.h','include/linux/pm_wakeup.h','include/linux/extcon-provider.h',
          'include/linux/power_supply.h','drivers/video/fbdev/core/fbmem.c'):
    p=W/n;dest=R/'raw/native-api'/n;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest)
# Exact declarations/configuration confirm the public event gap, not just names.
assert 'CONFIG_FB_NOTIFY=y' in (B/'.config').read_text()
stock=json.loads((R.parent/'battery-bringup-02/dt/x505x/selected-power-tree.json').read_text())
charger=next(x for x in stock if x['path'].endswith('/qcom,qpnp-smb5'))
cp=charger['properties'];profiles=[x for x in stock if x['path'].startswith('/qcom,battery-data/') and x['path'].count('/')==2]
def cells(p):return [int(p['hex'][i:i+8],16) for i in range(0,len(p['hex']),8)]
limits={n:cells(cp[n]) for n in ['qcom,fv-max-uv','qcom,fcc-max-ua','qcom,usb-icl-ua','qcom,thermal-mitigation']}
assert limits=={'qcom,fv-max-uv':[4400000],'qcom,fcc-max-ua':[2000000],'qcom,usb-icl-ua':[2000000],
               'qcom,thermal-mitigation':[2000000,1500000,1000000,800000,500000,200000]}
relevant=[x for x in stock if x['path'].startswith(charger['path']) or x['path'].startswith('/qcom,battery-data')
          or '/qpnp,qg' in x['path'] or '/vadc@3100' in x['path'] or '/vadc@3500' in x['path']]
(R/'raw/stock-resource-evidence.json').write_text(json.dumps(relevant,indent=2)+'\n')
manifest=[]
for p in sorted((R/'staging').glob('*')):
    if p.suffix in ('.c','.h'):manifest.append(f'{sha(p)}  {p.name}\n')
(R/'DONOR_SHA256SUMS').write_text(''.join(manifest))
frozen=json.loads((A/'raw/donor-classification.json').read_text())['files']
required={f'drivers/power/supply/qcom/{p.name}' for p in (R/'staging').glob('*') if p.suffix in ('.c','.h')}
shared={'drivers/power/supply/qcom/pmic-voter.c','include/linux/pmic-voter.h','drivers/of/of_batterydata.c','include/linux/of_batterydata.h'}
rows=[]
for item in frozen:
    p=item['path'];name=pathlib.PurePosixPath(p).name
    if p in required:cls='REQUIRED_NOW';why='SMB5 object/header closure; preserved byte-exact in staging, not ported'
    elif p in shared:cls='SHARED_BUT_ALREADY_PHASE_A';why='Use the scoped Phase-A voter/profile implementation/interface'
    elif name.startswith(('qg-','qpnp-qg','fg-')) or 'batterydata-interface' in name:
        cls='QG_ONLY';why='No full gauge/algorithm port in Phase B'
    elif name in ('qpnp-revid.c','qpnp-revid.h','qpnp-adc.h','qpnp-adc-common.c','qpnp-adc-voltage.c','phy-msm-usb.c'):
        cls='REQUIRED_NOW';why='Required provider/interface semantics; adapt native APIs, do not import the whole provider'
    elif name in ('schgm-flash.h',):cls='REQUIRED_NOW';why='Unconditional PMI632 initializer coupling'
    elif 'smb1355' in name or 'qnovo' in name or 'parallel' in name:
        cls='OPTIONAL_FEATURE';why='Generic parallel/advanced capability; physical population not established'
    elif item['classification']=='UNUSED':
        cls='POLICY_NOT_REQUIRED_FOR_TBX505X';why='Donor build/header scaffolding; use target native API, not a source import'
    elif item['classification']=='LATER_POLICY':
        cls='UNKNOWN';why='Transitive provider/policy scope needs compiler and semantics proof after the stop is resolved'
    else:cls='UNKNOWN';why='No claimed compiler closure through this candidate at the safety stop'
    rows.append(dict(path=p,sha256=item['sha256'],classification=cls,reason=why))
(R/'raw/smb5-candidate-classification.json').write_text(json.dumps(rows,indent=2)+'\n')
counts=dict(collections.Counter(x['classification'] for x in rows))
closure_table='\n'.join(f"| `{x['path']}` | {x['classification']} | {x['reason']} |" for x in rows)
closure='''# SMB5 dependency closure at the safety stop

**Compiler-verified complete SMB5 closure: NOT ESTABLISHED.** The initial exact-donor build tried qpnp-smb5, smb5-lib, battery and step-chg-jeita concurrently. All four stopped on missing vendor headers. Flash/storm were in the requested object list but were not reached by this failed build. This does not prove that merely replacing those headers completes the closure.

Six required donor C files: qpnp-smb5.c, smb5-lib.c, battery.c, step-chg-jeita.c, schgm-flash.c, storm-watch.c. Six local headers accompany them: smb5-lib.h, smb5-reg.h, battery.h, step-chg-jeita.h, schgm-flash.h, storm-watch.h. They are byte-exact diagnostic inputs in staging/, with DONOR_SHA256SUMS. No directory import and no QG implementation were added to the kernel worktree.

battery.c is charger-master, not an optional secondary path: its FCC/FV/USB_ICL callbacks forward requests to the main supply and its elections are consumed by smblib. step-chg-jeita is required by both stock flags; flash init is called in the PMI632 hardware initializer; storm-watch protects weak-adapter fault paths. Parameter conversion and USB/APSD are in smb5-lib, not independent donor C files. Phase-A voter/profile/PM/SDAM support remains reproducible.

Native subsystem dependencies: power_supply, extcon-provider, regulator, regmap/SPMI MFD, IIO ADC, threaded IRQs, workqueues, alarmtimer, wakeup_source, OF and device/class APIs. Board Y-cable/USB-ID/off-mode state and thermal display/call state are real policy dependencies. Their absence must not be replaced by fixed values or CONFIG_KERNEL_CUSTOM_P407.

Classification applies to all 204 frozen candidate files from Phase A. REQUIRED_NOW can mean a required semantic provider boundary, not permission to copy the vendor provider. UNKNOWN is retained where the failed compiler run did not determine transitive scope. Full compiler-opened header/symbol closure remains a future gate.

Counts: COUNTS.

| Candidate | Classification | Decision |
| --- | --- | --- |
TABLE
'''.replace('COUNTS',json.dumps(counts,sort_keys=True)).replace('TABLE',closure_table)
report('SMB5_DEPENDENCY_CLOSURE.md',closure)
# Reclassify the 59 established missing properties for actual six-file usage.
propdata=json.loads((A/'raw/power-supply-classification.json').read_text())['properties']
all_source={p.name:p.read_text() for p in (R/'staging').glob('*') if p.suffix in ('.c','.h')}
descriptors=set()
for array in re.findall(r'static enum power_supply_property \w+\[\]\s*=\s*\{(.*?)\};',all_source['qpnp-smb5.c'],re.S):
    descriptors.update(re.findall(r'POWER_SUPPLY_PROP_\w+',array))
cross={'CHARGE_DONE','CHARGING_ENABLED','DEBUG_BATTERY','RESISTANCE_ID','RECHARGE_SOC','SOC_REPORTING_READY',
       'INPUT_CURRENT_SETTLED','INPUT_VOLTAGE_SETTLED','PARALLEL_DISABLE','PARALLEL_MODE','PARALLEL_BATFET_MODE',
       'PARALLEL_FCC_MAX','BUCK_FREQ','FCC_STEPPER_ENABLE','PE_START','INPUT_CURRENT_LIMITED'}
adaptrows=[]
for p in propdata:
    token=p['symbol'];name=token.removeprefix('POWER_SUPPLY_PROP_')
    use=[n for n,s in all_source.items() if token in s]
    if not use:cls='DEFERRED_QG_PROPERTY' if 'QG' in p['classification'] or p['classification']=='QUALCOMM_PRIVATE_EXPOSED_USERSPACE' else 'UNUSED_ON_TBX505X'
    elif name=='SYSTEM_TEMP_LEVEL':cls='UNUSED_ON_TBX505X'
    elif name=='RESISTANCE':cls='EXISTING_STANDARD_EQUIVALENT'
    elif name in cross:cls='CROSS_DRIVER_REQUIRED'
    elif token in descriptors:cls='USERSPACE_VISIBLE_REQUIRED'
    else:cls='INTERNAL_COMPAT_PROPERTY'
    decision='NOT IMPLEMENTED; preserve typed semantic boundary, never cast private ordinal through native power_supply'
    if cls=='USERSPACE_VISIBLE_REQUIRED':decision='Donor descriptor ABI candidate; required only if retaining this donor userspace ABI. Exact X505X userspace need remains unproved; NOT IMPLEMENTED'
    if cls=='DEFERRED_QG_PROPERTY':decision='No SMB5 C/header consumer in this closure; defer gauge ABI'
    if cls=='UNUSED_ON_TBX505X':decision='Not an operative consumer here; SYSTEM_TEMP_LEVEL is orphan writeability case, use existing CHARGE_CONTROL_LIMIT for thermal level'
    if cls=='EXISTING_STANDARD_EQUIVALENT':decision='Read RESISTANCE -> native INTERNAL_RESISTANCE only if identical microOhm semantics; no writable alias; NOT IMPLEMENTED'
    adaptrows.append(dict(property=token,donor_ordinal=p['donor_ordinal'],classification=cls,files=use,decision=decision,implemented=False))
(R/'raw/smb5-property-classification.json').write_text(json.dumps(adaptrows,indent=2)+'\n')
report('SMB5_POWER_SUPPLY_COMPAT.md',f'''# SMB5 property compatibility at the stop

**Implemented private adaptations: 0. Global enum additions: 0. Aliases: 0. Core changes: 0.**

The Phase-A list of 59 absent properties is reused and classified against only the six SMB5 C files and six local headers. Counts: {json.dumps(dict(collections.Counter(x['classification'] for x in adaptrows)),sort_keys=True)}. The table is a requirements inventory, not a completed compatibility implementation. USERSPACE_VISIBLE_REQUIRED denotes a candidate needed to preserve the donor's descriptor contract; it does not establish that stock X505X userspace requires every such property.

Existing standard properties retain their native API only where donor units and meaning match: PRESENT, ONLINE, VOLTAGE_NOW, CURRENT_NOW, TEMP, STATUS, HEALTH, CAPACITY, CONSTANT_CHARGE_CURRENT_MAX, CONSTANT_CHARGE_VOLTAGE_MAX, INPUT_CURRENT_LIMIT, CHARGE_CONTROL_LIMIT/MAX. Actual/settled current is not an input limit, INPUT_SUSPEND is not an arbitrary charge behavior, and recharge-SOC operations are not merely a standard threshold assignment. Standard get/set callback signatures do not authorize passing donor private enum IDs to the core.

Missing private charger types (POGO, THUB, USB_FLOAT, HVDCP variants), Type-C role/mode constants and parallel mode values are additional enum/semantic gaps beyond the 59 property tokens. They need scoped internal enums and truthful standard reporting. No global type enum modification was made.

Proposed boundary: typed per-device master/main operations for limits, settled readings and parallel state; typed gauge operations for battery-ID/readiness/debug state/recharge, paired with native standard measurements. No QG implementation, SOC/current/capacity fallback, or fake success endpoint was supplied. Missing provider must remain an error and retain an independent charge inhibit in a future port.

Property-translation behavior is UNTESTED because no adapter exists. Tests exercised unchanged donor policy and Phase-A election semantics, not a fabricated property translator.

| Missing donor property | Classification | SMB5 files | Decision |
| --- | --- | --- | --- |
'''+ '\n'.join(f"| `{x['property']}` | {x['classification']} | {', '.join(x['files']) or 'none'} | {x['decision']} |" for x in adaptrows))
resources=[]
for n in relevant:
    if not n['path'].startswith(charger['path']+'/'):continue
    p=n['properties'];row={'path':n['path'],'reg':cells(p['reg']) if 'reg' in p else [],'irq_names':[],'irq_tuples':[]}
    if 'interrupt-names' in p:row['irq_names']=bytes.fromhex(p['interrupt-names']['hex']).decode().rstrip('\0').split('\0')
    if 'interrupts' in p:
        c=cells(p['interrupts']);assert len(c)%4==0
        row['irq_tuples']=[c[i:i+4] for i in range(0,len(c),4)]
        assert len(row['irq_names'])==len(row['irq_tuples'])
    resources.append(row)
resource_table=[]
for n in resources:
    for name,t in zip(n['irq_names'],n['irq_tuples']):
        resource_table.append(f"| `{n['path'].split('/')[-1]}` | `{name}` | `<{' '.join(hex(x) for x in t)}>` |")
(R/'raw/resource-map.json').write_text(json.dumps(resources,indent=2)+'\n')
report('PMI632_RESOURCE_MAP.md','''# PMI632 SMB5 resources — preserved stock evidence

Authority: battery-bringup-02/dt/x505x/selected-power-tree.json, matched X505X configuration already validated in prior phases. No firmware or variant analysis was repeated. raw/stock-resource-evidence.json retains the selected existing nodes and raw property bytes. Numeric stock phandles are evidence, not portable binding labels.

Controller 0x0200f000; PM8953 USIDs 0/1; PMI632 USIDs 2/3. Charger under USID2: CHGR 0x1000, DCDC 0x1100, BATIF 0x1200, USBIN 0x1300, TYPEC 0x1500, MISC 0x1600, FLASH 0xa600; each span 0x100. Constants in smb5-reg.h map the first six banks; schgm-flash owns flash constants. DCIN 0x1400 is a generic donor bank and is not a selected stock child. Do not assume a Type-C physical connector from the peripheral name; donor checks hardware mode registers.

Parent MFD regmap and current qcom_pmic_get provide the native boundaries. Donor qcom,pmic-revid phandle maps revision/errata information, not an invented silicon revision. Silicon revision remains unknown pending a separately authorized hardware stage.

dpdm-supply references the stock USB PHY regulator provider (phandle0xcb); native regulator ownership is required. Stock OTG current limit1A concerns source mode, not allowed charging FCC. USB-state TLMM86, pogo-state90, OTG-enable94, pogo-enable130, input OVP25; stock cells have flags0. Donor manually interprets USB/pogo state low as present. Descriptor polarity must be verified per line, not blindly applied globally. USB-ID124 and Y-cable support strap127 are USB-policy coupling, not SMB5 DT GPIO properties.

Charger qcom,chg-vadc and QG qcom,qg-vadc refer to PMI632 ADC0x3100; battery-ID/thermistor channels0x4b/0x4a. Stock ADC thermal monitor0x3500 is separate. Native IIO channel names, raw/processed scale and supplier 30k thermistor behavior remain unadapted. SDAM0xb100/0x100 belongs to QG persistence; SMB5 has no direct SDAM call. Phase-A NVMEM adapter remains shared support, not permission to share QG writes. Battery-data phandle0xcd names both profiles.

FCC/FV/USB_ICL elections are created by battery.c; CHG_DISABLE and event-specific votes are in smblib. Registration, callback ownership and destruction ordering require the master/main interface in CHARGER_MASTER.md.

Named IRQ tuples below are exact stock USID/peripheral/interrupt/trigger cells. The donor walks children and uses of_irq_get_byname; it requests only entries with non-null handlers, not every stock name. Preserve missing/unsupported names visibly and verify required fault/wakeup handlers before any bind. No IRQ was requested in this task.

| Stock child | IRQ name | Exact tuple |
| --- | --- | --- |
'''+ '\n'.join(resource_table)+'\n\nNo DTS fragment was created, no enabled node was added, and no DT build or deployment occurred.')
report('SAFETY_PARAMETER_AUDIT.md',f'''# Safety parameters and source order

No Phase-B production driver/default was permitted to compile or bind. Values below reuse exact stock evidence; related 4.9.122 source is not exact production source.

| Parameter | Approved value | Provenance | Donor consumption / gap |
| --- | --- | --- | --- |
| Float | 4400000uV | DT qcom,fv-max-uv; both profiles qcom,max-voltage-uv | parse_dt -> HW_LIMIT FV vote and profile FV; generic parameter max4800000uV is not a board ceiling |
| FCC | 2000000uA | DT qcom,fcc-max-ua; both profiles qcom,fastchg-current-ma=2000 | parse_dt -> HW_LIMIT FCC vote; generic range max3000000uA is not an approved default |
| USB ICL | 2000000uA | DT qcom,usb-icl-ua | **Order defect:** subtype config runs before DT parsing and selects3000000uA fallback from zeroed chip->dt; later parse does not recompute hw_max_icl_ua |
| Thermal | 2000000/1500000/1000000/800000/500000/200000uA | DT qcom,thermal-mitigation | six cells; level0 removes thermal vote, levels1..5 use table[1..5], level6 disables charge |
| Warm FV | 4150000uV | supplier JEITA FV profile ranges | Keep separate from board4400000uV maximum |
| Charger termination | -170mA, encoded0xffffff56 | DT qcom,chg-term-current-ma | Preserve signed conversion and signed16-bit/big-endian threshold encoding; distinct from QG270mA |
| Recharge | 4350mV and99%SOC | DT auto-recharge-vbat-mv / auto-recharge-soc | preserve source selection/order; truthful SOC provider is deferred |
| Watchdog bark/bite | related source64s/8s | DRIVER_DEFAULT / absent bark override in exact DT | actual production firmware state unknown; do not call this validated stock timing |
| Safety timer | no explicit recovered DT override | FIRMWARE/UNKNOWN runtime value | preserve donor register behavior; unknown timer state is not license to disable it |
| Lower termination threshold | zeroed source field if absent | DRIVER_DEFAULT; chg-term-base-current-ma absent | audit exact source behavior before deployment |

Source order evidence: {refs('qpnp-smb5.c',['rc = smb5_chg_config_init(chip)','rc = smb5_parse_dt(chip)','chg->hw_max_icl_ua =','chip->dt.usb_icl_ua > 0','PMI632_MAX_ICL_UA'])}. Probe allocates chip with devm_kzalloc. smb5_chg_config_init consults chip->dt.usb_icl_ua before smb5_parse_dt populates it. The later HW_LIMIT ICL vote uses hw_max_icl_ua. The stock USB property is therefore not a reliable2A hard ceiling in this related source sequence. Normal charger-type votes may lower it, but their presence does not repair every setter/direct-register path.

Required future correction: parse and validate board limits before deriving subtype limits, or recompute after parsing with checked prerequisites; enforce immutable board ceilings on all setter/direct-write paths as well as votes; profile/thermal votes may only lower them. Missing/invalid limit, battery-ID, temperature or selected-profile readiness keeps persistent inhibit. No fallback may select3A or4.8V. This is a required design correction, not an implemented patch.

Host tests characterize donor register clamping at the generic3A/4.8V ranges, and separately exercise actual Phase-A MIN voters with explicit stock2A/4.4V HW_LIMIT votes. They do not prove the unported driver has board clamps.
''')
report('CHARGER_MASTER.md',f'''# Charger-master interface audit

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
''')
report('USB_APSD.md','''# USB / APSD audit

Status: donor logic preserved and tested in a host harness; native USB policy and hardware driver UNPORTED.

USB presence comes from USBIN status plus board GPIO interpretation; VBUS is read through the charger ADC path, not a guessed voltage. APSD_STATUS done and APSD_RESULT select UNKNOWN/SDP/CDP/DCP/OCP/FLOAT/QC types. SDP100mA/500mA and CDP1.5A retain capability-aware selection. DCP2A is a policy target subject to lower capability/AICL/thermal votes, not a universal input limit. QC/HVDCP and Type-C source-high constants include3A generic values; exact stock qcom,hvdcp-disable is present and PMI632 sets pd_not_supported. Preserve capability gating; no fast-charge feature was enabled.

Pogo overrides APSD on active-low board state; Y-cable/THUB can override that result. This changes ICL override and AICL restart behavior. Host tests exercised UNKNOWN/read-error, SDP/CDP/DCP/OCP/FLOAT/HVDCP2/HVDCP3, QC override, POGO and THUB precedence. They do not establish physical charger capability.

Extcon emits USB/USB_HOST and properties; native extcon-provider exists. It is a notification boundary, not a replacement for USB-ID ADC/support-strap/off-mode input. Current drivers/usb has no read_otg_id_adc, ycable_need_support or off_mode provider (raw/native-api-audit.json). Donor provider in phy-msm-usb.c reads VADC_AMUX1_GPIO, compares physical microvolts against60000 and600000 and samples board GPIO127. Its ADC read error becomes0 in one path, which can misclassify an unpowered hub; the port must propagate an invalid state and inhibit affected source/input transitions, not repeat that error coercion.

Native IIO processed voltages generally use IIO channel units; explicitly verify the selected VADC channel and scale to donor microvolts once. USB role/OTG/board-route ownership must prevent simultaneous source/sink/backfeed. No Android PHY directory or CONFIG_KERNEL_CUSTOM_P407 bypass was imported.

Future conservative fast-charge design can keep stock HVDCP-disable/PD unsupported and stock2A ceiling while preserving APSD/AICL/fault handlers. It cannot delete unknown pogo/Y-cable states or pretend every input is DCP.
''')
report('POGO.md','''# Pogo / secondary charging path

**PRESENT in the exact stock X505X charging configuration.** The validated selected DT has qcom,pogo-state-gpio TLMM90 and qcom,pogo-enable-gpio TLMM130, alongside USB-state86 and OTG-enable94. This proves described board-path support, not an accessory's presence or a live electrical test.

Donor POGO_SUPPORT is defined in smb5-lib.h. Pogo low state can override APSD, choose1.5A policy, set ICL override, restart AICL, and change GPIO routing against OTG. No distinct pogo power_supply object appears in this six-file closure; POGO/THUB are private charger-type states within the USB/main path. battery.c forwards to that path. Do not equate this with generic SMB1355 parallel hardware: the overlay describes parallel chargers but physical population remains UNKNOWN.

Y-cable is an additional donor USB-PHY coupling via read_otg_id_adc, ycable_need_support and off_mode. The stock support strap127 is read in provider code, not a validated portable SMB5 binding. GPIO/role ownership, active levels and current selection need an actual scoped provider interface. None was fabricated or ported.
''')
report('THERMAL_JEITA.md','''# Thermal / JEITA semantics — primary blocker

**SAFETY_SEMANTICS_BLOCKED.** Donor qpnp-smb5.c:3052 thermal_notifier_callback distinguishes FB_EARLY_EVENT_BLANK + FB_BLANK_UNBLANK from FB_EVENT_BLANK + FB_BLANK_POWERDOWN. Both event constants are absent in current7.1.3 include/linux/fb.h. The exact callback isolated with minimal test declarations fails on exactly those two identifiers (build/06-thermal-api-diagnostic.log). No matching named legacy/MSM/panel event provider was found in current include/, drivers/video or drivers/gpu. CONFIG_FB=y and CONFIG_FB_NOTIFY=y are enabled, so native notifier registration exists; it does not recreate the removed blank/unblank events. Defining numeric constants would yield a disconnected thermal event path without a real equivalent producer.

This is not merely a display diagnostic: the callback schedules thermal_fb_notifier_resume_work, which sets LctThermal and passes either a zero level or the reserved thermal level into smblib_set_prop_system_temp_level. smblib suppresses positive thermal level application while backlight is off and not in a call. Missing event timing/state changes real FCC/CHG_DISABLE votes. Replacing early unblank with a suspend notifier, polling backlight brightness, constant screen state, or deleting THERMAL_CONFIG_FB has no established stock-equivalent ordering. Display/GPU modifications were expressly excluded. A faithful scoped event contract must be resolved before production SMB5 porting continues. No required thermal path was stubbed or removed.

The stock six-cell charger mitigation table is independent of both supplier thermistor curves and die/connector handling: level0 removes the thermal vote; levels1..5 use1.5/1.0/.8/.5/.2A; level6 disables charging rather than indexing table[6]. Base2A is a separate immutable board ceiling. Host tests cover these indices, invalid levels, screen-off suppression/reserved state and call-active application with the actual Phase-A voter.

Both ATL and Sunwoda profile trees remain byte-identical in the Phase-A common parser. Their battery-ID tolerance, profile raw JEITA hard/soft thresholds, software FCC/FV ranges and thermistor lookup must stay distinct. raw/stock-resource-evidence.json preserves profile cells. Phase-A tests again passed both complete sets of16 LUTs and ~56/~21kOhm selection; no-match remains no profile. Charger mitigation cells are not those thermistor LUTs. Temperature must come from a valid typed gauge/IIO boundary, not synthetic25C.

Selected DT enables software JEITA and step charging and hardware die temperature mitigation. Connector internal pull100k is present; qcom,hw-connector-mitigation is absent, so do not claim an enabled connector mitigation equivalent. Native IIO/raw supplier conversion is deferred and must preserve thresholds/units.

Donor jeita_update_work marks jeita_configured=true even through failures and checks IS_ERR without consistently handling NULL profile; get_config_work can mark config_is_read despite exhausted failures. Normal hardware init can disable hardware JEITA compensation while software configuration/provider readiness is incomplete. The eventual port needs truthful profile/config readiness plus a persistent inhibit, complete resource ownership and error propagation. No fake gauge or thermal success was supplied.
''')
report('SMB5_API_ADAPTATIONS.md','''# Native API adaptation inventory

**Production adaptations implemented in Phase B: 0.** Safety stop preceded production edits. The following mapping records work required after resolution; it is not a claim of successful backporting.

| API | Donor/current incompatibility | Required mapping / status |
| --- | --- | --- |
| power_supply | standard API exists;59 private properties and private types do not | native standard properties; typed private ops; descriptor/user ABI review — UNIMPLEMENTED |
| extcon | provider-side allocate/register/set-state/properties | include native extcon-provider.h, retain capability/exclusivity and notification errors — UNIMPLEMENTED |
| IIO | qpnp_get_vadc/qpnp_vadc_read vendor API absent | device-scoped IIO; validate raw/processed voltage/temperature scale, supplier lookup and error states — UNIMPLEMENTED |
| PMIC revision | qpnp-revid.h/get_revid_data absent | include soc/qcom/qcom-spmi-pmic.h; qcom_pmic_get, map subtype/rev fields, reject unknown revision rather than guess — UNIMPLEMENTED |
| regulator | donor regulator registration/owner conventions | native regulator_config device/of_node/driver data and current devm registration signature; audit enable/disable ownership — UNIMPLEMENTED |
| SPMI/regmap | parent regmap exists | retain exact address/mask/width/error behavior; do not duplicate bus ownership — UNIMPLEMENTED |
| threaded IRQ | native of_irq_get_byname/devm_request_threaded_irq | retain name/trigger/oneshot/wakeup; controlled shutdown/unwind — UNIMPLEMENTED |
| workqueues | APIs exist; donor lifetime incomplete | unregister event producers before synchronous drain of ALL works, including arb_monitor/pl_taper — UNIMPLEMENTED |
| alarmtimer | donor callback return differs from native void callback | use audited Phase-A PM pattern for sleepable work, cancel alarm before work drain — UNIMPLEMENTED |
| wakeup_source | native registration takes device + name | device-scoped registration, balanced hold/release, return allocation failure — UNIMPLEMENTED |
| class/device | legacy owner/class_attrs fields | current class_groups/attribute groups and lifetime cleanup — UNIMPLEMENTED |
| platform probe/remove | current remove callback void | explicit void removal with proper owner drain; no cast of callback type — UNIMPLEMENTED |
| devm actions | native cleanup actions available | preserve failures and add actions only after successful resource creation — UNIMPLEMENTED |
| DT helpers/GPIO | old numeric GPIO/vendor phandles | native named fwnode/OF and descriptor ownership; explicit stock active levels; validate lengths/limits — UNIMPLEMENTED |
| thermal display events | early/unblank/powerdown event identifiers removed | **BLOCKED**, no proven stock-equivalent observer; no macros or no-op helpers used |

Compiler diagnostics: initial donor attempt failed at qpnp-revid.h (three objects) and of_batterydata.h (one). These are known interface gaps, not an instruction to copy vendor headers. The isolated thermal diagnostic then proves the safety event gap with current headers. No warnings were hidden with casts.

Host-only adaptation: APSD for-loop index int -> size_t to eliminate -Wsign-compare against its fixed ten-element array. The original failing diagnostic is retained in tests/smb5-logic/compile-attempt-1.log; the adapted excerpt hash and exact original body hash are in extraction-receipt.json. This change exists only in generated test code and is NOT a Phase-B source patch. Logging-unused parameters are ignored in host-only mocks; safety signedness warnings are not suppressed.
''')
report('KCONFIG_KBUILD.md','''# Kconfig / Kbuild status

No production SMB5 option or Kbuild integration was added because the mandatory safety-stop condition was confirmed before production edits. The new worktree remains exactly the completed Phase-A baseline. CONFIG_QCOM_BATTERY_COMMON=m is unchanged. No running kernel/tablet config was modified.

The preserved final.config is byte-identical to Phase-A baseline.config (SHA2566b152c1a807e81cdf57248f3eaa180ec618021177dac47eb12297b945c7c2f36). Native baseline rebuild uses Clang/LLD22.1.8, ARCH=arm64, W=1, LOCALVERSION= and pahole1.31; modpost/BTF passed. Target release7.1.3-msm89x7.

staging/Makefile is an external diagnostic composite listing only the six required donor objects. It is not sourced by kernel Kbuild, not committed to the worktree and not a deployable module. tests/thermal-api/Makefile builds only the diagnostic object against current headers and intentionally fails on removed events.

After resolving safety semantics, introduce CONFIG_CHARGER_QCOM_SMB5 as a separate tristate depending on QCOM_BATTERY_COMMON and required native providers (power_supply, IIO, extcon, regmap/SPMI, regulator, OF, alarmtimer as used). Keep voter/profile/PM support in the common module with namespace imports. Do not add an enabled DT node or install/load a module. The full driver must have a reviewed bind barrier for this compile-only stage; unbound DT alone must not be described as a read-only probe implementation.
''')
imports=subprocess.check_output(['/usr/lib/llvm-22/bin/llvm-nm','--undefined-only',str(R/'build/baseline-qcom-battery-common.ko')]).decode()
(R/'build/baseline-imports.txt').write_text(imports)
names=[l.split()[-1] for l in imports.splitlines()]
export_table={l.split()[1]:l.split()[2:] for l in (B/'Module.symvers').read_text().splitlines()}
unresolved=[n for n in names if n not in export_table];assert not unresolved
exports=[l.split() for l in (R/'build/baseline-Module.symvers').read_text().splitlines()]
assert len(names)==51 and len(exports)==25
for name,args in [('baseline-elf.txt',['-h','-S']),('baseline-modinfo.txt',['-p','.modinfo'])]:
    (R/'build'/name).write_bytes(subprocess.check_output(['/usr/lib/llvm-22/bin/llvm-readelf',*args,str(R/'build/baseline-qcom-battery-common.ko')]))
assert 'vermagic=7.1.3-msm89x7 SMP' in (R/'build/baseline-modinfo.txt').read_text()
assert '.BTF' in (R/'build/baseline-elf.txt').read_text()
sym=dict(scope='reproduced Phase-A common module only',imports=names,exports=[x[1] for x in exports],unresolved=unresolved)
(R/'raw/baseline-symbol-closure.json').write_text(json.dumps(sym,indent=2)+'\n')
report('SYMBOL_CLOSURE.md','''# Symbol closure

**SMB5/master final imports/exports and unresolved count: NOT MEASURED.** The full donor build did not reach link/modpost. No SMB5 .ko exists. Zero unresolved private symbols is not claimed, and no fake provider was introduced to obtain it. Required unadapted edges include qcom_batt_init/deinit, voter/profile interfaces, ADC/revid providers, board USB-ID/support/off-mode and missing private supply/type semantics.

The reproduced Phase-A common module alone has51 native imports,25 GPL exports in QCOM_BATTERY_COMMON,0 unresolved imports against the accepted kernel Module.symvers. Its full symbol evidence is raw/baseline-symbol-closure.json, baseline-imports.txt and baseline-Module.symvers. This closure is not an SMB5 closure.

| Reproduced common import | Accepted provider |
| --- | --- |
'''+ '\n'.join(f'| `{n}` | `{export_table[n][0]}` |' for n in names)+
        '\n\nCommon GPL exports (namespaced):\n\n'+ '\n'.join(f'- `{x[1]}`' for x in exports))
report('COMPILE_LOG.md','''# Compile evidence

Clang22.1.8 / LLD22.1.8 / pahole1.31; AArch64; kernelrelease7.1.3-msm89x7. Exact tool version text and binary hashes are retained in build/ and VERIFICATION.json.

| Build | Result | Compiler warnings/errors | Link/BTF |
| --- | --- | --- | --- |
| Phase-A reproduction in new worktree | PASS |0 warnings /0 errors | native modpost + BTF PASS |
| Six-file unadapted donor diagnostic | FAIL |0 warnings /4 fatal missing-header errors | NOT REACHED |
| Exact donor thermal callback/current headers | FAIL |0 warnings /2 undeclared-event errors | NOT ATTEMPTED |
| Phase-A host voter/profile regression | PASS |0 final warnings/errors | host executable, ASan/UBSan |
| Donor host logic initial APSD index | FAIL |1 -Wsign-compare diagnostic promoted to error | host only |
| Donor host logic after documented test-only index repair | PASS |0 final warnings/errors | host executable, ASan/UBSan |

Baseline logs01..04 show olddefconfig, modules_prepare, clean and four C recompiles. Config remained byte-identical. The baseline script initially looked for the external-M output .ko under O= rather than the source M= directory, and artifact copying failed after the successful build. The collection path was corrected; diagnose.py collected the already successful fresh build. This was a script path error, not a missing or reused module. Kbuild external M= emits object artifacts under M=; the separate O= directory contains generated kernel headers/config/vmlinux. These generated source-directory artifacts are ignored and git remains clean.

Donor error handling: all four concurrent errors were understood as missing vendor interfaces; they were not bypassed by wholesale vendor-header imports. The thermal callback was isolated to obtain a targeted current-header diagnostic without those unrelated fatal includes. Required thermal observer semantics had no established native mapping, so production adaptation stopped as requested. The isolated test declarations contain no implemented hardware control or linking stubs.

Full SMB5 warnings/link/symbol closure are UNVERIFIED. No install/insmod/probe, DT or initramfs build/deployment, SPMI transaction, tablet connection or display/GPU change occurred.
''')
report('TESTS.md','''# Hardware-free static tests

**42,065 assertions PASS under ASan/UBSan:**21,306 reproduced Phase-A assertions and20,759 donor-logic/election assertions. Neither suite accesses hardware. No sanitizer diagnostics were reported.

Phase-A tests compile the actual new-worktree voter.c and battery-data.c with test-only host facsimiles. They revalidate replacement/disable/MIN/MAX/SET_ANY and callback ordering, concurrency/allocator failures, both exact supplier profile sets,16 LUTs each,~56kOhm ATL/~21kOhm Sunwoda and no-match handling. Original authoritative profile analysis was reused.

SMB5 tests extract six named donor functions with source line and SHA receipts: get/set_charge_param, get/set_aicl_cont_threshold, get_apsd_result and set_prop_system_temp_level. The actual Phase-A voter.c is included; register/GPIO/provider reads and writes are memory-only controlled fixtures. Production code contains no fake API implementations. One APSD array induction variable is explicitly changed to size_t only in the host excerpt, with original failing signedness log preserved; the other five bodies are unchanged.

| Required topic | Actual coverage | Limit |
| --- | --- | --- |
| Parameter conversion | FCC/FV range clamp, rounding, decode; two-range AICL conversion; read/write error propagation | donor hardware ranges3A/4.8V; no board safety claim |
| Votable interaction | real MIN and SET_ANY with thermal/board/profile/request votes | no unported master hardware callback execution |
| Current clamping | requests0..3.5A bounded by explicit2A MIN HW vote; donor parameter clamps characterized | driver init-order/direct-write gap remains |
| Voltage clamping | requests3.6..5V bounded by explicit4.4V MIN HW vote; donor range characterized | no ported writer-path proof |
| Thermal lookup | level0,1..5,6 disable, negative/high/zero-table invalid; screen-off reserved suppression; call-active apply | absent native display observer intentionally unresolved |
| Charger type | APSD unknown/read-failure, seven basic/QC results, QC override, POGO/THUB precedence | no native role/board/provider mapping or electrical test |
| Property translation | NOT IMPLEMENTED / NOT TESTED | do not claim a nonexistent adapter passed |

Compiler diagnostic tests independently confirm missing vendor headers and the exact thermal event mismatch. They are expected failures, not successful module tests. Host pure-policy results do not complete SMB5 compiler/link/BTF closure or authorize a probe.
''')
report('PATCH_SERIES.md','''# Patch series

Phase-B patch count: **0**, because required safety semantics blocked production edits. Existing Phase-A patch is preserved separately as patches/0001-qcom-battery-phase-a-common.patch, SHA2563a15c5d367a6410a15af3a26d944dd6efa6081d95bacb784461cd93aa70adad5. It was checked/applied against accepted baseline and committed only in the new worktree. The Phase-A worktree/index were not modified.

No empty or diagnostic-only patch is presented as a charger port. staging/ contains unchanged selected donor diagnostic inputs, not a patch. source/ is the reproduced Phase-A baseline, not new SMB5 source. No active or disabled DTS change was prepared.

Future architectural split remains provisional: scoped master/private provider support; SMB5 common/JEITA/flash/storm adaptation; PMI632 top-level driver and board safety guard. Keep existing Phase A separate and exclude active DT enablement. Exact split must follow the resolved ownership and thermal/USB event contracts.
''')
report('FIRST_DEPLOYMENT_DESIGN.md','''# Safest future hardware stage — design only

**NO: this donor's normal SMB5 probe cannot be called read-only or guaranteed charging-inhibited.** There is no proven passive-probe mode in the source. No such mode was implemented or executed here.

qpnp-smb5 probe calls smblib_init (master elections, JEITA work, notifiers) before smb5_init_hw, which writes USB options/HVDCP gates, connector mode, PMI632 SMB_EN, reruns APSD, invokes flash initialization, programs thermal/watchdog/termination/recharge settings, changes JEITA control and explicitly removes the DEFAULT charging-disable vote. Initial-status handlers, delayed work, IRQs and removal/shutdown can also write. A single DT flag or one CHG_DISABLE vote does not make those paths read-only or establish source/sink inhibition. Some getters/policy notifications can themselves trigger follow-up control work.

Safest first future stage is a separately reviewed observation driver/tool with **no SMB5 normal probe**: explicit allowlist of proven non-destructive reads via the already owned regmap/IIO providers; no writers, mask-update APIs, elections/control callbacks, GPIO output changes, regulator operations, APSD rerun, IRQ handlers, alarm or policy work. Keep the observation driver unbound until separately authorized. Each register must first be proved not read-to-clear and provider reads must be reviewed for side effects; conversion-triggering ADC reads must be labeled as such, not globally called read-only hardware access.

USB presence can be designed around USBIN RT/status and POWER_PATH_STATUS; charger type around APSD_STATUS/RESULT if detection is already complete, otherwise report unavailable and never rerun APSD. VBUS needs a validated existing ADC channel/scale. Battery temperature requires the correct ATL/Sunwoda thermistor/provider/profile selection and a valid reading, otherwise report unavailable. Charger fault/status registers require an explicit non-clearing register/width list from hardware documentation. These are candidate observations, not an approved read allowlist. Existing stock charger state must not be inferred or changed by the observer.

An inhibited full-driver probe would be a later **write-capable** design: establish exclusive ownership and deliberate charger/input/source inhibit before any initialization producer; retain a non-removable guard; gate every direct-register/control path, IRQ/work/notifier/sysfs/regulator callback including unwind/shutdown; check2A/4.4V ceilings, selected-profile/temperature/readiness and fault/watchdog behavior; never unvote the guard automatically. QG/private provider readiness and all shutdown ordering must be real. This requires explicit authorization to change hardware and is not part of Phase B.

No hardware stage is recommended while the thermal observer, USB/pogo/role boundary, source-order ceiling defect and provider/profile/fault behavior remain unresolved. Tablet remains untouched.
''')
baseline_sha=sha(R/'build/baseline-qcom-battery-common.ko')
report('WORKTREE.md',f'''# Isolated Phase-B worktree

Worktree: `/home/user/tbx505x/worktrees/battery-phase-b-smb5-src`; Windows access `\\\\wsl$\\Debian\\home\\kerem\\tbx505x\\worktrees\\battery-phase-b-smb5-src`. Branch `codex/battery-phase-b-smb5`.

Accepted source baseline `{identity['accepted_baseline']}`. Verified Phase-A patch copied/applied here, then committed as `{identity['phase_a_baseline_commit']}`; tree `{identity['phase_a_baseline_tree']}`. Initial worktree and post-Phase-A commit status were clean. Final status is clean; zero Phase-B production edits. Phase-A's original uncommitted source/index status and binary diff remain identical. Shared Git worktree/branch metadata was necessarily added; no Phase-A commit/reset/stash was performed.

All12 Phase-A source files matched authoritative SOURCE_SHA256SUMS before worktree creation and again before diagnostics; manifest SHA25618c4dac15328d89a6669e2b3793d2fcab16761a5f179782d384fd4c31e910f84. Donor12 staged file identities remain pinned to related commit115aa7f0b35f16fda3c7f3b9b08715471849cc25; not claimed exact production source.

Separate kernel build inputs: `/home/user/tbx505x/worktrees/battery-phase-b-smb5-build`, copied config/accepted symvers/BTF-bearing vmlinux with hashes in raw/worktree-identity.json. Reproduced common compilation used fresh clean objects, current same12 source bytes and exact same config; all four C objects, modpost and BTF passed with zero warnings. Rebuilt common module SHA256 `{baseline_sha}`; this is NOT an SMB5 module. Different debug/build paths produce different ELF bytes from the preserved Phase-A artifact SHA256433ac6bf074a2198d95c0a455b3c88fde04552aae057243f2e4a85ec9bd014ed. No bit-for-bit reproducibility across those changed paths is claimed.

External M= common-module artifacts are emitted into the new source module directory by native Kbuild; O= retains generated target kernel state. Diagnostic outputs stay under this output's staging/tests directories. No original build object or deployment file changed. scripts/bootstrap.py and raw/worktree-identity.json preserve exact preparation checks.
''')
report('00-SUMMARY.md',f'''# TB-X505X Phase B — safety stop

**SAFETY_SEMANTICS_BLOCKED**

Phase B began in a new clean worktree based on the hash-verified completed Phase-A patch. The common AArch64 module rebuilt for7.1.3-msm89x7 with Clang22.1.8, identical config,0 warnings, modpost and BTF PASS. The existing Phase-A checkout and all authoritative prior evidence were preserved.

Required donor thermal blank/unblank events affect FCC/charge-disable votes but are absent in7.1.3. An isolated exact-callback/current-header compiler diagnostic confirms two missing event constants; no equivalent named observer was found. CONFIG_FB_NOTIFY=y supplies registration but does not restore those events. Mapping numeric constants, no-op registration, fixed screen state or deleting the policy would not preserve required stock thermal semantics. Your explicit stop rule therefore stopped production porting. No new kernel source/DT/config integration was applied.

Further safety finding: donor subtype config runs before DT parsing, so its initial USB hard ceiling takes the3A fallback even though validated stock DT specifies2A. Generic parameter ranges also permit3A FCC and4.8V FV. These are identified repair prerequisites, not approved defaults.

| Requested result | Actual result |
| --- | --- |
| SMB5 production files ported |0; six C + six headers preserved byte-exact as diagnostic inputs |
| Compiler-verified SMB5 closure | not established; four fatal missing-header errors before link |
| Charger-master | required battery.c; interface/ownership/removal audit recorded; unported |
| Private property adaptations |0;59 existing missing properties reclassified against this closure;0 global additions/aliases/core edits |
| USB/APSD | donor pure policy tested; native board/role/provider mapping unresolved; stock HVDCP-disable retained as evidence |
| Pogo | PRESENT in exact stock configuration; no fabricated implementation |
| Thermal/JEITA | required thermal observer BLOCKED; both supplier data sets retained; donor readiness/lifetime gaps documented |
| Safety provenance | exact stock DT/profile4.4V/2A FCC/2A USB and six thermal cells; defaults/firmware unknowns labeled |
| Tests |42,065 ASan/UBSan assertions PASS; property translator does not exist and is untested |
| Warnings/errors | baseline0/0; donor diagnostic0/4; thermal diagnostic0/2; host final0/0 after one recorded test-only index fix |
| SMB5 unresolved symbols | unknown; link/modpost not reached; no fake provider |
| Patches |0 Phase B;1 existing Phase-A patch preserved separately |
| SMB5 module SHA256 | unavailable: no SMB5 module built |
| Worktree | /home/user/tbx505x/worktrees/battery-phase-b-smb5-src |
| First hardware design | normal probe writes hardware; separate audited observer first; no read-only probe claim |

All18 requested reports, source/donor manifests, accepted config, tool versions, hashes, raw diagnostics and host tests are preserved. No tablet connection, deployment, load, probe, register transfer, reboot, charging/current/voltage action or display/GPU modification occurred.

**One recommended next action:** resolve a device-scoped thermal event contract that preserves stock early-unblank/powerdown and call-state vote behavior, without display/GPU changes; then resume the isolated compile-only port with the mandatory board-limit ordering correction.
''')
report('NEXT_ACTION.md','''# One next action

Resolve and document a device-scoped thermal event contract preserving the donor early-unblank/powerdown and call-state FCC/charge-disable behavior on7.1.3, without display/GPU changes. Require a real producer, defined ordering/lifetime and failure behavior; numeric event aliases, fixed state or no-op registration are insufficient. Resume production compile-only work only after that safety mapping is established; retain the separately identified mandatory board-limit ordering correction. No hardware deployment.
''')
verification=dict(classification='SAFETY_SEMANTICS_BLOCKED',phase_b_ported_files=[],phase_b_patch_count=0,
                  phase_a_preserved_patch_count=1,smb5_module_sha256=None,smb5_link_attempted=False,
                  private_property_adaptations=0,global_property_enum_additions=0,power_supply_core_edits=0,
                  baseline_module_sha256=baseline_sha,baseline_imports=51,baseline_exports=25,baseline_unresolved=0,
                  baseline_build_warnings=0,raw_donor_errors=4,thermal_api_errors=2,
                  tests_phase_a_assertions=21306,tests_smb5_logic_assertions=20759,tests_total=42065,
                  property_translation_tested=False,worktree=str(W),baseline=identity['phase_a_baseline_commit'],
                  source_manifest_sha256=sha(R/'SOURCE_SHA256SUMS'),donor_manifest_sha256=sha(R/'DONOR_SHA256SUMS'),
                  config_sha256=sha(B/'.config'),compiler_sha256=sha(pathlib.Path('/usr/lib/llvm-22/bin/clang')),
                  pahole_sha256=sha(pathlib.Path('/home/user/tbx505x/session-2026-09-27/abi-repair-01/tooling/dwarves-build/pahole')),
                  worktree_clean=True,tablet_accessed=False)
(R/'VERIFICATION.json').write_text(json.dumps(verification,indent=2)+'\n')
print(json.dumps(verification,indent=2))
