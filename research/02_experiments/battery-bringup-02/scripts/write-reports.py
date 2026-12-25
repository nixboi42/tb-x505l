import hashlib,json,pathlib,re,shutil,struct
R=pathlib.Path(__file__).resolve().parents[1]; PREV=R.parent/'battery-bringup-01'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def write(name,s): (R/name).write_text(s.strip()+'\n',encoding='utf-8')
def load(p):return json.loads(p.read_text(encoding='utf-8'))
X={n['path']:n['properties'] for n in load(R/'dt/x505x/boot/candidate-001.json')}
L={n['path']:n['properties'] for n in load(PREV/'stock/boot/candidate-001.json')}
SP='/soc/qcom,spmi@200f000';PM=SP+'/qcom,pmi632@2';CH=PM+'/qcom,qpnp-smb5';QG=PM+'/qpnp,qg';BD='/qcom,battery-data';ADC=PM+'/vadc@3100'
CONF='SHARED_X505L_X505X_CONFIRMED';CLASS='X505L_POWER_CONFIG_IDENTICAL_AND_REUSABLE'
for p in [CH,QG,BD]:assert p in X
comparison=load(R/'raw/x505x-x505l-candidate-comparison.json');assert len(comparison)==84 and all(n['exact_dtb_bytes_identical'] for n in comparison)
base=R/'baseline';base.mkdir(exist_ok=True)
for rel in ['current/live.dtb','current/live.dts','current/live.json','current/live.config','KERNEL_SUPPORT.md','raw/02-live-driver-audit.txt','raw/VERIFICATION.json']:
 dest=base/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(PREV/rel,dest)
for name in ['qcom_smbx.c','qcom-smbchg.c','pmi8994_fg.c','Kconfig','Makefile']:
 matches=list((PREV/'source-audit').rglob(name))
 for f in matches:
  dest=base/'source-audit'/f.relative_to(PREV/'source-audit');dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(f,dest)
shared_paths=[p for p in X if p==SP or p.startswith(PM) or p.startswith(BD) or 'thermal-zones' in p or p=='/soc/usb@78db000']
selected=[{'path':p,'properties':X[p]} for p in shared_paths]
write('dt/x505x/selected-power-tree.json',json.dumps(selected,indent=2))
rows=[];raw=[]
def cell(prop):
 if prop is None:return 'ABSENT'
 b=bytes.fromhex(prop['hex']);v=prop['value'].replace('|','\\|')
 if len(b)>96:return f"{len(b)} bytes; SHA256 `{hashlib.sha256(b).hexdigest()}`"
 return f"`{v or 'boolean present'}`; hex `{prop['hex'] or '(empty)'}`"
for p in shared_paths:
 for k in sorted(set(X[p])|set(L.get(p,{}))):
  a=X[p].get(k);b=L.get(p,{}).get(k);assert a==b,(p,k)
  safety=not k.startswith(('#','phandle','linux,phandle','label','compatible','status'))
  rows.append(f"| `{p}` / `{k}` | {cell(a)} | {cell(b)} | YES | {'YES / policy-resource' if safety else 'Topology/identity'} | {CONF} |")
  raw.append({'path':p,'property':k,'x505x':a,'x505l':b,'same':True,'safety_critical':safety,'confidence':CONF})
write('raw/power-property-comparison.json',json.dumps(raw,indent=2))
prop_table='| Property | X505X | X505L | Same? | Safety-critical? | Confidence |\n| --- | --- | --- | --- | --- | --- |\n'+'\n'.join(rows)
thermal=R/'firmware/x505x/vendor/etc/thermal-engine.conf';tl=PREV/'stock/vendor/etc/thermal-engine.conf'
if not tl.exists():
 hits=list((PREV/'stock').rglob('thermal-engine.conf'));assert len(hits)==1;tl=hits[0]
assert thermal.read_bytes()==tl.read_bytes()
xcfg=R/'dt/x505x/stock.config';lcfg=PREV/'stock/stock.config'
if not lcfg.exists():
 hits=list((PREV/'stock').rglob('stock.config'));assert len(hits)==1;lcfg=hits[0]
assert xcfg.read_bytes()==lcfg.read_bytes()
suppliers=['qcom,atl_4850mah','qcom,sunwoda_4850mah'];supplier_rows=[]
for name in suppliers:
 p=BD+'/'+name
 for k in sorted(set(X[p])):
  supplier_rows.append(f"| `{k}` | {cell(X[BD+'/'+suppliers[0]].get(k))} | {cell(X[BD+'/'+suppliers[1]].get(k))} | {'YES' if X[BD+'/'+suppliers[0]].get(k)==X[BD+'/'+suppliers[1]].get(k) else 'NO'} |")
 break
lutrows=[]
for p in X:
 if p.startswith(BD+'/') and p.count('/')==3:
  props=X[p];b=b''.join(k.encode()+b'\0'+bytes.fromhex(v['hex']) for k,v in sorted(props.items()))
  lutrows.append(f"| `{p}` | {len(b)} | `{hashlib.sha256(b).hexdigest()}` | YES |")
sample_uv=[673183,672469,673053]
sample_rows=[];measurements=[]
for uv in sample_uv:
 mv=uv//1000;den=(1875*1000)//mv-1000;ohm=(100000*1000+den//2)//den;analog=100000*uv/(1875000-uv)
 sample_rows.append(f'| {uv} | {mv} | {ohm} | {analog:.1f} | {ohm//1000} | ATL |')
 measurements.append({'raw_input':uv,'interpreted_uv_related_source':uv,'stock_integer_model_ohm':ohm,'continuous_model_ohm':analog,'best_profile_by_related_source':'ATL','physical_manufacturer':'UNKNOWN'})
write('raw/battery-id-interpretation.json',json.dumps(measurements,indent=2))
receipt=load(R/'source/x505x/retrieval-receipt.json');assert not receipt['errors']
variant=[]
for f in (R/'source/x505x').rglob('*'):
 if f.suffix not in ['.c','.h','.dtsi','.dts','.sh','.mk'] and f.name not in ['Makefile','Kconfig']:continue
 for i,line in enumerate(f.read_text(encoding='utf-8',errors='replace').splitlines(),1):
  if re.search(r'X505[XL]|CONFIG_KERNEL_CUSTOM_P407|qg-batterydata-(atl|sunwoda|scud)|using_battery',line,re.I):variant.append({'file':str(f.relative_to(R)),'line':i,'text':line})
write('raw/source-variant-matches.json',json.dumps(variant,indent=2))
write('X505X_FIRMWARE_CANDIDATES.md',f'''
# Exact X505X firmware candidates

Accepted: `TB-X505X_USR_S001149_2210181725_Q00015_ROW.zip`, recovered from the [exact product directory](https://mirrors-obs-2.lolinet.com/firmware/lenowow/2019/Tab_M10_HD/TB-X505X/). [Archive URL](https://mirrors-obs-2.lolinet.com/firmware/lenowow/2019/Tab_M10_HD/TB-X505X/TB-X505X_USR_S001149_2210181725_Q00015_ROW.zip).

Product identity was checked in the recovered `firmware/x505x/image/build.prop`, not inferred from the archive name:

| Field | Recovered value |
| --- | --- |
| Product/model/device | Lenovo TB-X505X / TB-X505X |
| OTA model / region | LenovoTB-X505X_ROW / ROW |
| Software version | TB-X505X_S001149_221018_ROW |
| System fingerprint | Lenovo/TB-X505X/TB-X505X:10/QKQ1.191224.003/X505X_S001149_221018_ROW:user/release-keys |
| Android / build ID | 10 / QKQ1.191224.003 |
| Security patch | 2021-12-05 |
| Hardware platform | p400_pcb |
| External version | SHIPPING_LLG35003_T149_1018_FUSED |
| Embedded kernel | 4.9.205-perf+, clang 8.0.12; #1 SMP PREEMPT Tue Oct 18 17:52:58 CST 2022 |

Archive length 2,419,862,484 bytes, ETag `"68e5eea3-903c2bd4"`. Selective HTTP range recovery validated Content-Range/unchanged ETag, ZIP CRC and member SHA256. Full ZIP was not downloaded: no full original archive SHA is claimed. These are exact-product raw firmware contents from a public mirror; Lenovo cryptographic authenticity was not independently established. Binary `.t` identity members are opaque and were not presented as plaintext fingerprints.

| Recovered image | SHA256 |
| --- | --- |
| boot.img | `{sha(R/'firmware/x505x/image/boot.img')}` |
| dtbo.img | `{sha(R/'firmware/x505x/image/dtbo.img')}` |
| recovery.img | `{sha(R/'firmware/x505x/image/recovery.img')}` |
| vendor.img | `{sha(R/'firmware/x505x/image/vendor.img')}` |

Full member inventory and transfer receipts: `raw/x505x-zip-inventory.json`, `raw/x505x-recovery-receipt.json`, `raw/x505x-vendor-recovery-receipt.json`.

Local search covered project artifacts, prior candidate sets, session files, archives, Downloads and the stopped WSL filesystem. It recovered X505L Android firmware and old X505X Linux artifacts, but no verified local exact-X505X Android firmware before this download. The old X505X Linux artifacts lack charger/QG/profiles and are not stock evidence. Search inventories are retained under `raw/local-*` and `raw/wsl-artifact-inventory.txt`.

Other online leads, not selected as matched-release comparison inputs: [S001144 Android-Dumps](https://gitlab.com/Android-Dumps/lenovo/TB-X505X), [S001148 dump](https://github.com/XenStuff/lenovo_tb-x505x_dump). Their advertised fingerprints identify older releases; their raw images were not recovered or independently compared here. The accepted S001149 candidate is the matching release for the available X505L S001149 firmware. Conclusions are scoped to this pair, not every regional/historical build.
''')
write('X505X_POWER_DT.md',f'''
# Recovered X505X power device tree

84 validated FDTs: 20 boot, 22 DTBO, 42 recovery. Exact `.dtb`, lossless decoded `.json`, and readable `.dts` files are in `dt/x505x/`. The DTS is produced by the preserved FDT parser, with numeric cell values and absolute node paths; it is not a source DTS with recovered labels. `candidates.json` records original image offsets, root IDs and blob hashes.

Representative SDM429 base: boot candidate-001, msm-id `<0x162 0x0>`, PMIC ID `<0x10016 0x25 0x0 0x0>`, SHA `{sha(R/'dt/x505x/boot/candidate-001.dtb')}`. Matching board overlay candidate-019 carries board-ID `<8 2>`. These IDs agree with earlier live baseline evidence; actual stock bootloader selection was not replayed. Equality is proved across the full candidate set, so reuse does not depend on silently picking one favorable candidate.

| Component | Exact stock topology |
| --- | --- |
| Controller | `{SP}`, qcom,spmi-pmic-arb, 0x0200f000 |
| Primary PMIC | PM8953, USIDs 0/1 |
| Companion PMIC | PMI632, USIDs 2/3; charger/gauge under USID2 |
| Charger | `{CH}`, compatible qcom,qpnp-smb5 |
| Charger blocks | chgr 0x1000, dcdc 0x1100, batif 0x1200, USB 0x1300, typec 0x1500, misc 0x1600, flash 0xa600; each span 0x100 |
| Gauge | `{QG}`, compatible qcom,qpnp-qg |
| Gauge / SDAM | 0x4800/0x100 and 0xb100/0x100 |
| ADC | `{ADC}`, qcom,qpnp-vadc-hc + qcom,qpnp-adc-hc-pm5; 0x3100/0x100 |
| ADC ID / battery thermistor | channel 0x4b / 0x4a; 100k pull-up per related driver definition |
| ADC thermal monitor | vadc@3500, 0x3500/0x100 |
| Profiles | `{BD}`; phandle0xcd referenced by both SMB5 and QG; ATL + Sunwoda |

USB input, pogo/OTG board GPIOs, supply references, VBUS regulator and all named IRQ tuples are listed without alteration in `X505L_VS_X505X_POWER.md` and `raw/power-property-comparison.json`. SPMI IRQ tuples preserve USID/peripheral/interrupt/trigger cells. GPIO cells are stock phandle0xa (TLMM), pin and flags; never copy numeric phandles into a new DT. USB-state86, pogo-state90, OTG-enable94, pogo-enable130, OVP25; USB-ID124 belongs to USB OTG integration.

Stock overlay candidate019 contains generic SMB1355 I2C parallel-charger descriptions. Their physical population on this tablet is UNKNOWN. They do not prove that an additional parallel charger should be enabled. No overlay fixup changes the main SMB5/QG/battery-data configuration in the chosen board overlay.

Current DT has PMIC/ADC support but lacks charger/QG/battery-data. Its ADC uses mainline qcom,spmi-adc5; stock consumer phandle/API conventions cannot be pasted into it unchanged. Silicon revision is UNKNOWN; no SPMI register reads/writes were performed to establish it.
''')
write('X505L_VS_X505X_POWER.md',f'''
# X505L versus exact X505X stock power configuration

Result: **{CLASS}**, limited to the verified S001149 ROW releases. All 84 corresponding DT blobs are byte-identical, including every property and LUT, not just topology names. `raw/x505x-x505l-candidate-comparison.json` records both SHA256 values for each pair; direct bytes were compared. X505L source: `C:/Users/user/Downloads/TB-X505L_USR_S001149_2210181723_Q00015_ROW/image`.

Stock kernel configs are byte-identical (SHA `{sha(xcfg)}`). Vendor thermal-engine.conf is byte-identical (SHA `{sha(thermal)}`). Boot/recovery images and decompressed kernel binaries differ; this does not establish identical executable behavior or prove identical runtime register defaults. Product fingerprints/external version distinguish X505X LLG35003 and X505L LXF35008.

## Required fields and interpretation

| Field | X505X | X505L | Same? | Safety-critical? | Confidence |
| --- | --- | --- | --- | --- | --- |
| Float voltage | 0x432380 = 4400000 uv | Same encoded cells | YES | YES | {CONF} |
| FCC / USB ICL | 0x1e8480 = 2000000 ua each | Same encoded cells | YES | YES | {CONF} |
| Charger termination | 0xffffff56, signed-source interpretation -170 ma; source=1 | Same bytes | YES | YES | {CONF} |
| Recharge | SOC0x63=99; 0x10fe=4350 mv | Same bytes | YES | YES | {CONF} |
| QG iterm | 0x10e=270 ma; distinct from charger termination | Same bytes | YES | YES | {CONF} |
| Safety timer override | ABSENT in selected charger DT; runtime/default value UNKNOWN | ABSENT; runtime/default UNKNOWN | Same absence | YES | {CONF} for absence; UNKNOWN default |
| DC input peripheral / limit | No dedicated DC child or explicit DC ICL recovered; pogo GPIO present | Same absence/GPIO | YES | YES | {CONF} for description; physical routing UNKNOWN |
| Design voltage / explicit design-capacity cell | ABSENT; profile names encode4850mAh; do not replace FCC tables with4850 | Same absence/name | YES | YES | {CONF} for DT; design-voltage UNKNOWN |
| OCV / impedance / FCC tables | Complete QG pc-temp-v1/v2, pc-temp-z1/z2, fcc1/fcc2 tables preserved | Corresponding tables byte-identical | YES | YES | {CONF} |
| Thermistor / JEITA | Both supplier profiles; different raw supplier beta/thresholds | Same two profiles | YES between products | YES | {CONF} |
| Vendor thermal policy | quiet-therm-adc thresholds40000/42000/44000; clear38000/40000/42000; battery levels2/4/5 | Byte-identical file | YES | YES | {CONF} |

No dedicated RBATT-named profile subtree exists; stock QG uses pc-temp-z1 through z6 and pc-temp-y1 through y6 in addition to v1/v2 and fcc1/fcc2. Tables are retained in their original format, not translated to a different FG API. No omitted property was assigned a fabricated stock default.

## Every recovered power/ADC/profile/thermal property

Long arrays are identified by byte length and SHA256 here; `raw/power-property-comparison.json` contains their full original hex and cell rendering. Each row below is a comparison of original encoded properties. Units follow property names; raw thresholds remain raw ADC codes unless source interpretation is explicitly discussed.

{prop_table}
''')
write('BATTERY_ID.md',f'''
# Safe live battery-ID evidence

Read-only SSH through the already authorized connection collected existing sysfs inputs at 2026-10-06T00:09:04+03:00. Host key was pinned. No SPMI writes, forced ADC mode, charger/regulator configuration, reboot or deployment occurred. A normal IIO input read invokes its existing conversion path; no hardware configuration was manually forced.

IIO device0 name `200f000.spmi:pmic@2:adc@3100`. Live DT child channel@4b has reg0x4b, pre-scaling1:1, ratiometric, labelbat_id. Related7.1.3 source defines ADC5_BAT_ID_100K_PU=0x4b, labels it as IIO_TEMP but selects SCALE_HW_CALIB_DEFAULT, whose function returns microvolts with1875mV reference. Thus the unusual `in_temp_bat_id_input` file is interpreted as voltage here, not battery temperature. Sources are preserved under `source/current/`; they are RELATED_SOURCE rather than a proven byte-exact build of the shipped driver.

Stock exact DT chan@4b likewise selects ratiometric voltage scaling0 and 1:1 prescale; stock reference cell0x753=1875mV. Related downstream QG reads VADC_BAT_ID_PU2=0x4b, with100000ohm pull-up and1875mV reference.

Continuous divider model: R=100000*V/(1875000-V), with V inuv. Related stock integer model truncatesuv to mV, computes denominator=(1875000/mV)-1000, then rounds100000000/denominator, followed by ohm/1000 truncation for selection.

| Raw input | Model mV | Stock integer model ohm | Continuous model ohm | Integer kohm | In-range profile |
| --- | --- | --- | --- | --- | --- |
{chr(10).join(sample_rows)}

Result: battery-ID estimate approximately56kOhm; **ATL profile match supported under the recovered source model**. Exact physical manufacturer remains **UNKNOWN** because pack marking/EEPROM/stock battery-type output was not recovered, and exact shipped ADC/stock selection source equivalence was not proven. This evidence supports testing the selector; it does not authorize hard-coding a supplier or deleting Sunwoda.

Boot-ID remains `<UUID>`; active DTB/kernel/initramfs/extlinux SHA256 equal task01. `/sys/class/power_supply` remains empty. Raw sample log `raw/live-battery-id.txt`; calculations `raw/battery-id-interpretation.json`. No battery temperature/current/SOC measurement was inferred from unrelated ADC channels.
''')
write('PROFILE_SELECTION.md',f'''
# Profiles and selection

Exact X505X stock contains two supplier profiles, both also present byte-for-byte in matched X505L stock:

| Supplier | Exact battery-type | Nominal name capacity | ID cell | Container tolerance |
| --- | --- | --- | --- | --- |
| ATL | ATL_4850mAH_FG_averaged_MasterSlave_Jan3th2019 | 4850mAh | 0x38=56 kohm | 0xf=15% |
| Sunwoda (LWN) | LWN_Sunwoda_4850mAH_FG_averaged_MasterSlave_Jan3th2019 | 4850mAh | 0x15=21 kohm | 0xf=15% |

The raw DT specifies nominal IDs+tolerance, not explicit lower/upper cells. Related source `qpnp-qg.c:get_batt_id_ohm/qg_load_battery_profile` reads VADC_BAT_ID_PU2 and passes measured_ohm/1000 plus NULL battery-type to `of_batterydata_get_best_profile` in drivers/of/of_batterydata.c. It picks the closest **in-range** nominal ID. Integer limit=nominal*15/100: ATL limit8, accepted measured integer kohm48–64; Sunwoda limit3, accepted18–24. With integer truncation of measured ohm, these correspond to48000–64999 and18000–24999ohm under that implementation. Ideal continuous±15% intervals47.6–64.4 and17.85–24.15kohm are not the same as those integer boundaries.

Confidence: IDs/tolerance/profile bytes are {CONF}; arithmetic boundary and fallback interpretation is SAME_FAMILY_ONLY / RELATED_SOURCE (recovered source4.9.122 versus accepted firmware4.9.205). Exact S001149 boundary algorithm is not independently proven. The56k live estimate lies comfortably in ATL under either interpretation.

Fallback: the inspected selector returnsNULL if no profile is in range, rather than choosing an out-of-range closest profile. QG profile-load failure leaves profile_loaded false. The code's error/null handling and missing-battery/debug paths require review before any port; they do not establish a safe fallback charging policy. `using_battery` assigns ATL/LWN enum after type matching; it is not an SKU override. No X505X-versus-X505L selector conditional was found in the recovered subset. Multiple supplier profiles are valid stock options; this does not prove both have been physically installed in the user's tablet.

## Supplier properties

| Property | ATL | Sunwoda | Same between suppliers? |
| --- | --- | --- | --- |
{chr(10).join(supplier_rows)}

Both use max4400000uv, CC/CV4390000uv, fastchg2000ma, thermistor10kohm. Beta differs3435 versus3380. JEITA FCC triples are `<0 150 975000>, <151 450 2000000>, <451 500 2000000>`; FV triples `<0 150 4400000>, <151 450 4400000>, <451 500 4150000>`. Related step-chg-jeita source interprets temperature ranges in deci-degreesC (0–15.0,15.1–45.0,45.1–50.0); exact original cells are authoritative. Supplier raw threshold codes differ: ATL soft0x257d/0xfb3, hard0x3733/0xd93; Sunwoda soft0x2554/0xfdc, hard0x36b9/0xdbf. Source comments describe15/45C soft and0/50C hard; do not paste raw supplier-specific ADC codes across thermistor models.

FCC1 data ATL4729,4862,4961,4987,5005; Sunwoda4765,4883,4982,5023,5038 at temperature legends0,10,25,40,50. FCC2 ATL4941,4945,4970,4945,4945,4945; Sunwoda4945,4969,4988,4969,4984,4983 at encoded legends0xfffffff6,0,10,25,40,50 (first cell signed-source interpretation-10C). OCV and impedance curves also differ between suppliers. All corresponding supplier tables are identical **between X505X and X505L**.

| LUT subtree | Canonical property byte stream length | SHA256 (sorted property name+NUL+raw value) | Identical corresponding X505L subtree? |
| --- | --- | --- | --- |
{chr(10).join(lutrows)}

Canonical hashes are comparison aids, not hashes of original DT subranges. Complete original LUT bytes are retained in candidate-001.json/dtb and power-property-comparison.json. No profile, voltage, current or thermal value was changed.
''')
write('KERNEL_SOURCE_VARIANT_EVIDENCE.md',f'''
# Source and variant evidence

Checked [Lenovo open-source portal](https://pcsupport.lenovo.com/re/ko/solutions/HT511330); an exact source release matching X505X S001149/4.9.205 was not recovered. Related source recovered from [Lenovo-TB-X505X/android_kernel_lenovo_TB-X505X](https://github.com/Lenovo-TB-X505X/android_kernel_lenovo_TB-X505X), branch `{receipt['branch']}`, commit `{receipt['commit']}`. This is a community repository, not an authenticated Lenovo production release. Its Makefile reports4.9.122, so repository naming is not sufficient for EXACT_X505X_CONFIRMED source classification.

Recursive Git tree was complete/not truncated. {receipt['selected']} selected board/profile/power/ADC/build source files were retrieved without errors; repository metadata, pinned commit, full path tree, per-file URLs/SHA are preserved in source/x505x/repository.json, tree.json, retrieval-receipt.json. Content searches are scoped to that retrieved subset; no unsupported claim of searching every source blob is made.

| Recovered include link | Evidence |
| --- | --- |
| sdm429-mtp.dts | includes sdm429.dtsi and sdm429-mtp.dtsi |
| sdm429.dtsi | includes sdm439.dtsi |
| sdm439.dtsi | includes sdm439-pm8953.dtsi and sdm439-pmi632.dtsi |
| sdm439-pmi632.dtsi | includes pmi632.dtsi; battery-data includes ATL4850 + Sunwoda4850; both charger and QG reference the container |
| sdm429-mtp.dtsi | includes sdm439-mtp.dtsi |
| P407 alternatives | sdm439-p407/pmi632-p407 chain substitutes SCUD7000; not accepted for X505X S001149 |

Recovered normal shared family include chain explains the binary topology and profile values. Separate exact X505X and X505L production build invocations/include chains are **UNKNOWN**. There is no recovered explicit X505X/X505L split selecting different batteries; no such conditionals were found in inspected files. `CONFIG_KERNEL_CUSTOM_P407` is an observed alternative-product conditional, not evidence that this tablet uses P407. `raw/source-variant-matches.json` records all matched lines and paths.

The stronger equality proof is the actual firmware:84 corresponding X505X/X505L DT blobs and stock configs match byte-for-byte, and vendor thermal file matches. This proves shared compiled DT configuration for these releases even though exact corresponding production source remains unavailable. Decompressed stock kernel binaries differ; execution equivalence and timer/register defaults remain unproven.

Current7.1.3 source copied from the stopped WSL VHDX is also RELATED_SOURCE, not established byte-exact shipped source. Running config, driver registrations and symbol names are preserved from actual live reads in baseline/. No source checkout or live kernel was modified.
''')
write('APPLICABILITY.md',f'''
# Applicability

Overall decision: **{CLASS}** for the S001149 ROW stock configuration. Reusability means the corresponding original configuration is valid exact-X505X evidence for future design; it does not mean the downstream DT format can directly bind the current kernel or that deployment is approved by this task.

| Component / fact | Classification | Scope / limit |
| --- | --- | --- |
| X505X product/build identity and recovered firmware payloads | EXACT_X505X_CONFIRMED | Verified internal build.prop + kernel, public mirror; publisher signature not independently verified |
| PM8953/PMI632 topology, SMB5/QG compatible/resources/IRQs | {CONF} | All84 corresponding raw FDTs identical; live USIDs align |
| Charger float/FCC/ICL/termination/recharge/thermal cells | {CONF} | Exact stock bytes; missing timer overrides do not prove runtime defaults |
| ATL/Sunwoda profile IDs,15%tolerance, JEITA/FCC/OCV/impedance | {CONF} | Both valid in exactX505X stock; retain both and selection |
| Vendor thermal-engine.conf | {CONF} | Corresponding file byte-identical |
| Source selector integer boundaries/fallback implementation | SAME_FAMILY_ONLY | Related4.9.122 source; exact4.9.205 source not recovered |
| Existing live battery-ID raw samples / DT mapping | EXACT_X505X_CONFIRMED | Actual user's tablet read-only samples; mapping0x4b recorded |
| Estimated ID ~56kohm and ATL selector match | SAME_FAMILY_ONLY for source interpretation | Strong consistency evidence using recovered voltage/model; not independently calibrated against stock |
| Physical pack manufacturer, silicon revision | UNKNOWN | No pack marking/stock battery-type result or revision register audit |
| Generic overlay SMB1355 physical population | UNKNOWN | A DT description alone does not prove presence |
| Exact production source / kernel executable equivalence / omitted-policy defaults | UNKNOWN | Different kernel binary; matched source unavailable |

Safety-critical values have exact/shared stock authority before any proposal to use them. Future design must retain encoded values and model semantics and resolve current-driver API mapping. An exact profile may be reused without guessing a physical vendor if the original validated multi-profile selector is implemented; single-profile hard-coding remains unsupported. No safety value was guessed, patched or deployed.
''')
write('DRIVER_FEASIBILITY.md','''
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
''')
write('NEXT_ACTION.md','''
# One recommended next action

Prepare a scoped PMI632 SMB5/QG driver-port design for the current7.1.3 tree, using the recovered exactX505X resources and shared stock values. This is **DRIVER_AND_DT_REQUIRED**; begin with driver/API/dependency design before any DT enablement. Do not deploy or change charger settings during that design.

## Minimal future patch design (documentation only)

No actual DT patch or driver port was created here. After compatible drivers and selector behavior exist, keep future DT/profile changes separate from driver commits:

**0001 — PMI632 SMB5/QG DT topology.** Reuse existing PMI632 USID2/3 parent and controller. Describe SMB5 blocks1000/1100/1200/1300/1500/1600 and QG4800/SDAMb100 with exact named IRQ/resource map. Flasha600 is stock evidence, but its enablement is not required to obtain battery/charger reporting; port design must account for any consumer coupling. Resolve real revid, IIO battery-ID/thermistor channels, USB/VBUS/DPDM and board GPIO dependencies to target binding schemas. Create stable target labels instead of copying stock phandle numbers. Do not substitute SMB2/SMBCHG/PMI8994-FG compatibles. Keep consumers disabled until the complete driver/profile prerequisites exist; topology-only enablement must not start charging with implicit defaults. Do not enable generic SMB1355 overlay hardware without presence evidence. Avoid changes to display/GPU and unrelated regulators.

**0002 — Validated X505X battery profiles.** Add exact ATL4850 and Sunwoda4850 data with full FCC/OCV/impedance and temperature tables, raw beta/JEITA codes and56/21kohm+15%ID definition. Link both QG and charger to this container. Retain a validated resistor-based selector and explicitly handle no valid match; do not force ATL based solely on today's estimate. Preserve exact4400000uv float,2000000ua FCC/ICL, JEITA lower limits, recharge4350mV/99SOC and signed-source termination semantics. Make this profile support a prerequisite to enabling topology consumers. No different current/voltage/thermal tuning belongs in either patch.

Driver implementation commits would precede these two DT/profile changes and remain separately reviewable. Static acceptance must include exact target source identification, match/resource/schema correctness, dependency/API mapping, unit/sign checks, selector boundary/no-match behavior and full LUT checks. Later hardware validation/deployment is outside this task and must preserve the known display baseline. No reboot, module loading, firmware install or parameter write occurred here.
''')
write('00-SUMMARY.md',f'''
# Exact X505X power evidence recovered

**{CLASS}** for X505X S001149 ROW versus X505L S001149 ROW. Exact-product firmware was recovered and its identity checked from internal product/fingerprint/build properties and kernel4.9.205-perf+. All84 corresponding boot/DTBO/recovery DT blobs match X505L byte for byte. Stock kernel configs and vendor thermal-engine.conf also match. Kernel/image binaries and product identity differ, so runtime code/default equivalence is not asserted.

Topology: PM8953 USIDs0/1, PMI632 USIDs2/3; PMI632 `qcom,qpnp-smb5` charger (blocks1000/1100/1200/1300/1500/1600, flasha600), `qcom,qpnp-qg` gauge4800 and SDAMb100. Compatible/resources/IRQs, profile and safety cells are **{CONF}**. Current DT lacks charger/QG/profile nodes.

Profiles: ATL_4850mAH_FG_averaged_MasterSlave_Jan3th2019 (56kohm) and LWN_Sunwoda_4850mAH_FG_averaged_MasterSlave_Jan3th2019 (21kohm), nominal4850mAh names, tolerance15%. Related source integer selection accepts48–64 and18–24measured integerkohm respectively; exact production selector source is UNKNOWN. Existing live input gives approximately56kohm and supports ATL selection under that model; physical pack manufacturer remains UNKNOWN.

Stock limits: float4400000uv, FCC2000000ua, USBICL2000000ua, OTG1000000ua; profile fastchg2000ma, CC/CV4390000uv, charger termination raw0xffffff56 (related source signed-170ma), QGiterm270ma; recharge4350mV/99SOC. Thermal mitigation2000000/1500000/1000000/800000/500000/200000ua. Both suppliers have the same JEITA range/current/voltage policy but different thermistor beta3435/3380, raw threshold codes and FCC/OCV/impedance curves. Corresponding supplier profiles do not differ between X505X/X505L. Timer override and design-voltage cells are absent; runtime/default values UNKNOWN.

Current7.1.3: no demonstrated usable SMB5/QG drivers; enabled SMB2/SMBCHG/PMI8994-FG match other PMICs. Inspected current source is RELATED_SOURCE, exact shipped source UNKNOWN. Next work is **DRIVER_AND_DT_REQUIRED**, not DT_ONLY.

**One recommended next action:** prepare a scoped PMI632 SMB5/QG driver-port design for7.1.3 before DT enablement. `NEXT_ACTION.md` contains documentation-only separate future0001topology and0002validated multi-profile designs. No DT patch, port, deployment, reboot, charger setting or display/GPU change was made. Read-only live collection verified unchanged boot-ID and DTB/kernel/initramfs/extlinux hashes.

## Evidence map

- `X505X_FIRMWARE_CANDIDATES.md`: verified product/build, URLs, image hashes and provenance limits.
- `X505X_POWER_DT.md`: exact nodes/resources and candidate selection.
- `X505L_VS_X505X_POWER.md`: all recovered power/profile/ADC/thermal property comparisons, raw hex or full-array hashes.
- `BATTERY_ID.md` and `PROFILE_SELECTION.md`: live samples, source model, range/fallback limits and supplier differences.
- `KERNEL_SOURCE_VARIANT_EVIDENCE.md`: pinned community source, include chain and production-source uncertainty.
- `APPLICABILITY.md` and `DRIVER_FEASIBILITY.md`: per-component labels and port requirements.
- `dt/x505x/`:84 raw blobs with DTS/JSON and embedded stock config; `firmware/x505x/`:recovered images/build metadata/vendor policy; `raw/`:receipts, searches, byte comparisons and live read; `source/`:pinned related source.

All extracted images remain on disk. Bundle/manifest verification is recorded separately; the original full firmware ZIP was not downloaded, so its SHA256 is unavailable.
''')
print(json.dumps({'reports':10,'candidate_pairs':len(comparison),'power_properties':len(raw),'thermal_sha256':sha(thermal),'stock_config_sha256':sha(xcfg),'battery_id':measurements,'classification':CLASS},indent=2))
