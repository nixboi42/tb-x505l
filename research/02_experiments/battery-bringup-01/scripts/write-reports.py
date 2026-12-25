import hashlib, importlib.util, json, pathlib, re, struct, tarfile, zipfile
R=pathlib.Path(__file__).resolve().parents[1]
def load(p): return json.loads((R/p).read_text(encoding='utf-8'))
def write(p,s): (R/p).write_text(s.strip()+'\n',encoding='utf-8')
def h(b):return hashlib.sha256(b).hexdigest()
live=load('current/live.json'); stock=load('stock/boot/candidate-001.json'); candidates=load('dt-candidates.json')
S={n['path']:n for n in stock}; L={n['path']:n for n in live}
def v(n,k,default='absent'):return n['properties'].get(k,{}).get('value',default)
def cells(n,k):return struct.unpack('>%dI'%(len(bytes.fromhex(n['properties'][k]['hex']))//4),bytes.fromhex(n['properties'][k]['hex']))
def table(headers,rows):return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |']+['| '+' | '.join(str(x).replace('|','\\|').replace('\n',' ') for x in row)+' |' for row in rows])
SP='/soc/qcom,spmi@200f000'; PM=SP+'/qcom,pmi632@2'; CH=PM+'/qcom,qpnp-smb5'; QG=PM+'/qpnp,qg'
BOOT='<UUID>'
source=R/'source-audit/home/user/tbx505x/src/msm89x7-linux'
write('CURRENT_POWER_STATE.md',f'''# Current Linux power state

Captured 2026-10-05 23:36:20–23:36:22 and 23:40:16–23:40:18 Europe/Istanbul, boot `{BOOT}`. Linux `7.1.3-msm89x7`, AArch64.

`/sys/class/power_supply` is an empty directory. There are no supply devices, uevents, types, scopes, or standard battery/USB/mains properties to read. No capacity, charge status, battery presence, battery current, or battery temperature is exposed through power_supply. Charger operation and safety under Linux remain unverified.

SPMI is active with USIDs 0–3. PM8953 VADC and PMI632 ADC5 are bound and exposed as IIO devices 1 and 0. PMIC thermal zones work; these are not battery temperature. No charger/QG platform device is instantiated, and `devices_deferred` is empty. There is no logged charger/QG probe failure to explain the empty class.

`extcon0` is `extcon-usb-dummy` with `USB=1`; a dummy state is not proof of charger detection. Normal ADC sysfs reports `usb_in_v_div_16=5031472`, `vbat_sns=4265460`, `vph_pwr=4268187`; interpretation is approximately 5.03 V USB and 4.27 V battery/power sense under the driver's existing scaling. No conversion of `usb_in_i_uv=142928` to battery current is justified. `bat_id=673313` is retained as a driver-returned value, not interpreted as degrees or resistance. Battery-ID selection is unvalidated.

Raw baseline, all lsmod/hash/sysfs/log evidence: `raw/00-live-baseline.txt`; full dmesg: `raw/01-dmesg.txt`; driver registrations and ADC readings: `raw/02-live-driver-audit.txt`. Boot ID and boot/display hashes are unchanged at the final live capture.
''')
pmrows=[]
for usid,model in [(0,'PM8953'),(1,'PM8953 (second USID)'),(2,'PMI632'),(3,'PMI632 (second USID)')]:
    n=L['/soc@0/spmi@200f000/pmic@'+str(usid)]
    pmrows.append([model,usid,v(n,'compatible'),v(n,'reg'),'EXACT_TARGET_CONFIRMED (live DT identity)'])
write('PMIC_ID.md','# PMIC identification\n\n'+table(['Model','USID','Live compatible','reg','Confidence'],pmrows)+'''

Controller `/soc@0/spmi@200f000`, compatible `qcom,spmi-pmic-arb`, bus `spmi-0`; devices `0-00` through `0-03`. Two PMICs use two USIDs each; these are not four separate chips. Controller log reports PMIC arbiter v2. No silicon revision number is exposed in collected normal sysfs/logs; raw revision-register reads were not attempted. EXACT_TARGET_CONFIRMED above means the target's live DT and bound topology, not a newly measured chip marking/revision.

Stock SDM429 candidate `stock/boot/candidate-001` uses the same PM8953@0/@1 and PMI632@2/@3 names and SPMI IDs. Its root PMIC selection tuple is `<0x10016 0x25 0x0 0x0>`. This corroborates SAME_FAMILY_LIKELY hardware, without proving Lenovo SKU/battery identity.

PM8953: PON 0x0800; temperature alarm 0x2400; VADC 0x3100; RTC 0x6000; GPIO 0xc000. Current regulators are controlled through the RPM regulator node `qcom,rpm-pm8953-regulators`. PMI632: charger ranges 0x1000–0x1600 and flash 0xa600 in stock; QG 0x4800 with SDAM 0xb100 in stock; current ADC5 0x3100, disabled ADC-TM 0x3500, PBS 0x7400, SDAM 0xb600, GPIO 0xc000. PMI632 USID3 has LPG/vibrator/display bias peripherals; they are outside the proposed change scope.

Evidence: `current/live.dts`, `current/live.json`, `stock/boot/candidate-001.dts`, and live SPMI/sysfs logs. Stock revid nodes exist at 0x0100 for PM8953 and PMI632, but their presence is not a live revision measurement.
''')
counts={s:sum(c['source']==s for c in candidates) for s in ['boot.img','recovery.img','recovery-two-step.img','dtbo.img']}
rows=[[c['artifact'],c['identity'].get('model','—'),c['identity'].get('qcom,msm-id','—'),c['identity'].get('qcom,board-id','—'),c['identity'].get('qcom,pmic-id','—')] for c in candidates if c['source'] in ['boot.img','dtbo.img']]
write('STOCK_POWER_INVENTORY.md',f'''# Stock firmware inventory

Original firmware tree opened read-only. `build.prop` and fingerprint explicitly identify TB-X505L, Android 10, `X505L_S001149_221018_ROW`, product `lxf_p400_b02`. No supplied stock candidate root explicitly identifies TB-X505X. Full file sizes: `stock/file-inventory.json`.

Recovered validated flattened trees: {counts}. All DTBs, lossless hex property JSON, and numeric-phandle DTS renderings are inside `stock/`. Recovery images also embed the base and overlay candidates; extraction offsets and SHA256 are in `dt-candidates.json`. DTBO overlays are retained separately and have not been applied to a base or deployed.

Family candidate: boot candidate-001, SDM429 `<0x162 0>`, matching the running SoC ID. DTBO candidate-019 has board tuple `<8 2>`, matching the live board tuple, but these generic Qualcomm tuples do not prove an exact Lenovo SKU. Candidate-019 also adds SMB1355 parallel charger nodes on I2C; their physical presence is UNKNOWN and no such node is being copied. Its fixup target list does not target the base SMB5, QG, or battery-data nodes. The primary SMB5/QG/profile subtrees are identical between SDA429 candidate-000 and SDM429 candidate-001, supporting family reuse, not exact target validation.

`stock/stock.config` recovered from the stock kernel's IKCONFIG gzip payload: CONFIG_QPNP_SMB5=y, CONFIG_QPNP_QG=y, CONFIG_OF_BATTERYDATA=y. Decompressed kernel strings corroborate `qcom,qpnp-smb5`, `qcom,qpnp-qg`, `qpnp_qg_probe`, `pmi632_charger`, and SMB5 probe messages. Original image hashes: `stock/source-sha256.json`.

Vendor and system images were inspected with 7-Zip's read-only Android sparse/Ext support. `stock/vendor-power-files.txt`, `stock/vendor-config-inventory.txt`, and `stock/system-power-files.txt` preserve inventories. Vendor contains health service and `etc/thermal-engine.conf`, which monitors quiet-therm-adc and invokes battery mitigation levels. Listed modules are audio/WLAN; no separate SMB5/QG .ko was found, consistent with stock built-ins. System contains Android charger UI/resources, not a replacement hardware driver. No standalone battery profile file was identified in the inspected config inventories; full LUT data is embedded in DT. Firmware files (RPM, SBL, modem, DSP) exist, but their runtime battery behavior was not reverse engineered.

Existing project X505X artifacts: exact reviewed Linux boot DTB recovered from PRE_INSTALL.tar.gz, plus older target Linux baseline DTB recovered from WSL. The older file's name contains stock-active, but it is a Linux DT with lenovo,tbx505x; it is not exact Android stock battery evidence. No exact TB-X505X Android power DT/profile was recovered in the scoped project artifact search.

Candidate index:

'''+table(['Artifact','Model','SoC ID','Board ID','PMIC ID'],rows))
# Exact per-node properties for all relevant family power nodes.
selected=[n for n in stock if re.search(r'spmi|pm8953|pmi632|regulat|battery|thermal|usb|vadc|adc_tm|pon|rtc',n['path'],re.I) and not n['path'].startswith('/__symbols__')]
write('stock/selected-power-tree.json',json.dumps(selected,indent=2))
phandles={int(n['properties']['phandle']['hex'],16):n['path'] for n in stock if 'phandle' in n['properties']}
lines=['# Stock PMIC tree','', 'Source: stock SDM429 base candidate-001. SAME_FAMILY_LIKELY topology; SKU-specific settings are VARIANT_SPECIFIC/UNKNOWN for TB-X505X. Not an applied base+overlay tree.','', 'Every property below retains exact bytes as hexadecimal. Missing status means enabled by the usual OF availability rule; inherited interrupt-parent is recorded in its ancestor. Numeric phandles are original stock-local IDs and cannot be pasted into the live tree. Complete profile tables are also available in BATTERY_PROFILE.md and selected-power-tree.json.','']
for n in selected:
    lines+=['## `'+n['path']+'`','']
    rows=[]
    for k,p in n['properties'].items():
        val=p['value'] or '(boolean/empty)'
        refs=[]
        if ('supply' in k or k in ['interrupt-parent','qcom,pmic-revid','qcom,chg-vadc','qcom,qg-vadc','qcom,battery-data','pinctrl-0','pinctrl-1']):
            b=bytes.fromhex(p['hex'])
            if len(b)%4==0:
                refs=[phandles[x] for x in struct.unpack('>%dI'%(len(b)//4),b) if x in phandles]
        rows.append([k,'`'+val+'`','`'+p['hex']+'`',', '.join(refs) or '—'])
    lines+=[table(['Property','Rendered value','Raw hex bytes','Referenced stock node'],rows),'']
write('STOCK_PMIC_TREE.md','\n'.join(lines))
chrows=[]
for n in stock:
    if n['path'].startswith(CH+'/'):
        chrows.append([n['path'].split('/')[-1],v(n,'reg'),v(n,'interrupts','inherited/none'),v(n,'interrupt-names','none')])
write('CHARGER.md','''# Charger

Stock SDM429 family evidence identifies PMI632 SMB5 (`qcom,qpnp-smb5`), not the older SMBCHG/SMB2 or an inferred SMB1360. Parent has no reg itself; child peripheral ranges below describe the hardware. Exact target PMI632 identity is confirmed in live DT; use of this exact stock charger wiring/settings on X505X remains SAME_FAMILY_LIKELY / VARIANT_SPECIFIC.

Stock kernel CONFIG_QPNP_SMB5=y and its embedded strings confirm the driver. Authoritative downstream driver family is `drivers/power/supply/qcom/qpnp-smb5.c`, platform SMB5 driver plus smb5-lib. This is a reference mapping, not a claim that Lenovo's exact source revision was recovered. [Android kernel source](https://android.googlesource.com/kernel/msm/+/d1ec36b84cbeb31f743e520f295ea964d4fcc88d/drivers/power/supply/qcom/qpnp-smb5.c).

'''+table(['Child block','reg','IRQ tuples','IRQ names'],chrows)+'''

USB input is the 0x1300 USBIN block; charge control is the 0x1000 charger block, battery interface 0x1200, watchdog/thermal state at 0x1600, Type-C/micro-USB block 0x1500. Stock parent references PMI632 revid, DP/DM regulator, PMI632 ADC, battery-data, OVP IRQ GPIO25, USB-state GPIO86, pogo-state GPIO90, OTG-enable GPIO94, pogo-enable GPIO130. These GPIO/SKU details are VARIANT_SPECIFIC and are not confirmed on X505X. Thermal mitigation, software JEITA and step charging are declared. All exact current/voltage/termination/thermal properties are preserved in STOCK_PMIC_TREE.md; none is adopted as a target parameter.

Current live DT has no charger compatible/node. PMI632 VBUS regulator and Type-C nodes are disabled, but enabling them would not instantiate SMB5 or a battery gauge. Current enabled qcom_smbx (SMB2) matches only qcom,pmi8998-charger and qcom,pm660-charger in the inspected source; qcom-smbchg matches PMI8950/8994/8996. These drivers are DRIVER_INCOMPATIBLE for the recovered PMI632 SMB5 compatible. No qpnp-smb5 match/source was found in the inspected related 7.1.3 source. No charge enable or charger detection test was performed.
''')
qrows=[[n['path'],v(n,'reg'),v(n,'interrupts','none'),v(n,'interrupt-names','none'),v(n,'status','absent (enabled)')] for n in stock if n['path'].startswith(QG)]
write('FUEL_GAUGE.md','''# Fuel gauge / BMS

Stock family device uses PMI632 QGAUGE/QG, compatible `qcom,qpnp-qg`, with CONFIG_QPNP_QG=y and the `qpnp_qg_probe` string in the stock kernel. This is PMIC-integrated QG hardware with software/profile SOC processing; it is not the enabled PMI8994 SRAM fuel-gauge driver or an external I2C gauge. Exact SOC algorithm dependencies and any userspace QG policy remain outside the first-blocker stop.

'''+table(['Node','reg','IRQs','IRQ names','status'],qrows)+'''

Parent references `qcom,qg-vadc`=stock phandle 0xc2 (PMI632 ADC), revid 0xc8, and battery-data 0xcd. Profile selection includes explicit ATL/Sunwoda battery-type strings and resistance ID profiles 56/21 kohm with range 15%. Voltage/current FIFO and OCV interrupts originate at QG 0x4800, rather than the unrelated mainline PMI8994 register layout. Stock ADC has battery-ID/thermistor and charger/USB-related channels; exact channel properties and profile relationships are preserved in STOCK_PMIC_TREE.md. No battery-ID conversion or thermistor interpretation was invented for the running tablet.

Reference source family: [qpnp-qg.c match table](https://android.googlesource.com/kernel/msm/+/60e67638d95e7fd48f602b15729ea13c13c478d5/drivers/power/supply/qcom/qpnp-qg.c). [Original Qualcomm QG driver addition](https://android.googlesource.com/kernel/msm/+/e6b2f4a17ed594192172d63c215b388b1c3cc9c9) describes companion SOC, profile and SDAM code. These are corroborating primary-source references, not exact Lenovo source provenance.

Current live DT has no QG/BMS/fuel-gauge node or battery profile. CONFIG_BATTERY_PMI8994_FG=y is present in the running kernel, but inspected source matches only qcom,pmi8994-fg and qcom,pmi8996-fg. DRIVER_INCOMPATIBLE for PMI632 QG; QG source/match is DRIVER_MISSING in the inspected related source. Stock QG gauge use on the actual X505X remains SAME_FAMILY_LIKELY until exact stock evidence is recovered.
''')
profiles=[]
for n in stock:
    if n['path'].count('/')==2 and n['path'].startswith('/qcom,battery-data/'):
        profiles.append([n['path'],v(n,'qcom,battery-type'),str(cells(n,'qcom,batt-id-kohm')[0])+' kohm','4850 mAh in name (not a measured target capacity)','X505L_ONLY'])
write('BATTERY_PROFILE.md','''# Battery profiles

Two full device-family profiles are embedded in stock SDM429 candidate-001 and recovered exactly, including FCC-vs-temperature LUTs, OCV/percentage-vs-temperature tables, impedance/resistance-related z/y tables, JEITA data and thermistor properties.

'''+table(['Node','Type string','ID','Capacity evidence','Applicability'],profiles)+'''

X505L_ONLY means verified availability in the supplied X505L image, without evidence that the target pack accepts it. The same bytes also occur in SDA429 family candidate-000; that is evidence of shared stock family configuration, not a reason to promote either profile to EXACT_TARGET_CONFIRMED. The broader profile inventory below marks unselected candidates UNKNOWN. No profile is validated for deployment.

Selector: `/qcom,battery-data` qcom,batt-id-range-pct=15, phandle=0xcd; both SMB5 and QG reference it. ATL ID is 56 kohm, Sunwoda 21 kohm. Profile names encode 4850 mAh. FCC LUTs contain temperature-dependent measured/model capacities, not a validated X505X design-capacity property. Max voltage is encoded as 0x432380 (4400000 µV), and fast-charge current 0x7d0 (2000 mA); these are stock evidence only. Nominal/design voltage was not identified as an explicit property in these selected profiles. Raw thermistor beta, 10 kohm nominal thermistor, soft/hard JEITA thresholds, all tables and exact values are preserved under stock/boot/candidate-001.{dtb,dts,json}. No safety/current/voltage/profile value was changed.

The running bat_id ADC value 673313 cannot yet be mapped to 56/21 kohm without validating channel units, bias/reference circuitry, scaling and exact target selector semantics. It does not identify the battery vendor. Obtain exact X505X stock/profile and pack-ID evidence before any use.
''')
# Every stock battery-type profile and source occurrence, grouped without claiming applicability.
groups={}
for c in candidates:
    if not c['source'].endswith('.img'):continue
    ns=load(c['artifact']+'.json')
    for n in ns:
        if 'qcom,battery-type' not in n['properties']:continue
        subtree=[x for x in ns if x['path']==n['path'] or x['path'].startswith(n['path']+'/')]
        digest=h(json.dumps(subtree,sort_keys=True).encode())
        entry=groups.setdefault(digest,{'node':n['path'],'type':v(n,'qcom,battery-type'),'id':v(n,'qcom,batt-id-kohm'),'label':'UNKNOWN','occurrences':[],'canonical_subtree_sha256':digest})
        entry['occurrences'].append(c['artifact'])
        if c['artifact']==r'stock\boot\candidate-001':entry['label']='X505L_ONLY'
write('stock/battery-profile-inventory.json',json.dumps(list(groups.values()),indent=2))
with (R/'BATTERY_PROFILE.md').open('a',encoding='utf-8') as f:f.write('\nAll '+str(len(groups))+' distinct profile subtrees and occurrences (including other PMIC/SoC candidates): `stock/battery-profile-inventory.json`. Hashes here identify canonical property-hex JSON, not the original FDT byte range.\n')
rows=[
 ['SPMI controller','qcom,spmi-pmic-arb @0x200f000','same controller, bound','Yes','EXACT_TARGET_CONFIRMED controller','Yes'],
 ['PMIC nodes','PM8953 USID0/1 + PMI632 USID2/3','matching live compatibles/USIDs','Yes, DT topology','EXACT_TARGET_CONFIRMED target identity; stock SAME_FAMILY_LIKELY','Yes'],
 ['Regulators','downstream RPM/PMIC topology','RPM PM8953 regulators; bound consumers','functional subset; no wholesale equality','VARIANT_SPECIFIC settings','dependencies only'],
 ['Charger','qcom,qpnp-smb5; blocks 0x1000–1600','no charger node','NO: FIRST MISSING PIECE','SAME_FAMILY_LIKELY hardware; VARIANT_SPECIFIC settings','Yes'],
 ['Fuel gauge/BMS','qcom,qpnp-qg @0x4800 + SDAM0xb100','no gauge/BMS node','No','SAME_FAMILY_LIKELY','capacity/current/status'],
 ['Battery profile','ATL/Sunwoda 4850 profiles; IDs56/21','no battery-data/profile','No','UNKNOWN target; X505L_ONLY availability','stock QG/charging policy'],
 ['ADC','PM8953 VADC + PMI632 downstream ADC5/VADC','PM8953 VADC + PMI632 ADC5 bound','blocks match; binding/channel semantics differ','SAME_FAMILY_LIKELY','dependencies/telemetry'],
 ['USB/VBUS detection','SMB5 USBIN IRQs; DPDM; pogo/USB GPIOs','USB dummy extcon; VBUS regulator/typec disabled','partial USB stack only','VARIANT_SPECIFIC GPIO/connector path','charger input state'],
 ['Thermal channels','PMIC ADC-TM + JEITA/profile + vendor thermal engine','PMIC die temperatures; ADC-TM disabled','No stock battery policy equivalent','VARIANT_SPECIFIC','safe charging'],
 ['Charger IRQs','SPMI USID2 charger/USB/misc IRQ tuples','no charger IRQ consumers','No','SAME_FAMILY_LIKELY addresses','Yes'],
 ['Battery ID','stock 15% selector, 56/21 kohm profiles','bat_id channel output673313; selector absent','unvalidated','UNKNOWN pack identity','profile-dependent'],
 ['power_supply links','SMB5/QG registered supplies and dependencies','empty power_supply class','No','UNKNOWN exact stock runtime registration names','Yes']]
write('STOCK_VS_CURRENT_POWER.md','# Stock versus current power topology\n\n'+table(['Component','Stock','Current Linux','Match?','Variant confidence','Required?'],rows)+'''

First concrete blocker: charger DT description is absent, not merely status=disabled. Gauge and battery-data are also absent. This is a static diagnosis, not a claim that one DT patch would suffice: related source audit shows SMB5/QG support gaps. Do not substitute SMB2 compatibles or enable Type-C/VBUS as a shortcut. Stock generic board-ID/SoC-ID matches do not validate pogo GPIOs, current/voltage/thermal limits or battery profiles.
''')
config=(R/'current/live.config').read_text(encoding='utf-8')
confrows=[]
for sym in ['POWER_SUPPLY','SPMI','SPMI_MSM_PMIC_ARB','MFD_SPMI_PMIC','REGULATOR_QCOM_SPMI','QCOM_SPMI_VADC','QCOM_SPMI_ADC5','QCOM_SPMI_IADC','QCOM_SPMI_RRADC','QCOM_SPMI_TEMP_ALARM','QCOM_SPMI_ADC_TM5','BATTERY_PMI8994_FG','CHARGER_QCOM_SMBCHG','CHARGER_QCOM_SMB2','SMB1360','QPNP_SMB5','QPNP_QG','OF_BATTERYDATA']:
    found=re.search(r'^(?:CONFIG_'+sym+r'=.*|# CONFIG_'+sym+r' is not set)$',config,re.M)
    confrows.append([sym,found.group(0) if found else 'not a symbol in captured config (no invented enable option)'])
write('KERNEL_SUPPORT.md','''# Kernel support audit

Authority for what is running: `/proc/config.gz` captured into current/live.config, driver registrations and /proc/kallsyms names in raw/02-live-driver-audit.txt. KNOWN_GOOD_CONFIG from prior display work is a module-build config and differs from the live kernel config (including SMB1360/compiler); do not substitute it for the running config.

Inspected source copied read-only from the stopped WSL VHDX using 7-Zip: `/home/user/tbx505x/src/msm89x7-linux`, Makefile version7.1.3, branch hw/display-probe-02. It is RELATED_SOURCE, not proven byte-exact shipped kernel source. Copies are contained in source-audit/. All power/supply files were inspected; no SMB5/QG compatible match was found. One SMB1360 symlink could not be materialized under Windows; ordinary smb1360.c is present and the error is retained in source-extraction-log.txt. That unrelated I2C-driver symlink does not affect the SMB5/QG match conclusions.

'''+table(['Actual symbol','Running config'],confrows)+'''

'''+table(['Required component','Actual inspected source / match','Classification'],[
 ['SPMI controller / PMIC MFD','SPMI_MSM_PMIC_ARB=y; MFD_SPMI_PMIC=y; devices0–3 bound','DRIVER_PRESENT_ENABLED'],
 ['PMIC regulators','REGULATOR_QCOM_SPMI=y; live RPM regulators work','DRIVER_PRESENT_ENABLED'],
 ['PM8953 VADC / PMI632 ADC5','QCOM_SPMI_VADC=y / QCOM_SPMI_ADC5=y; IIO devices bound','DRIVER_PRESENT_ENABLED'],
 ['PMIC temperature alarm','QCOM_SPMI_TEMP_ALARM=y; PMIC thermal zones','DRIVER_PRESENT_ENABLED'],
 ['ADC thermal monitor5','QCOM_SPMI_ADC_TM5 not set; live node disabled','DRIVER_PRESENT_DISABLED'],
 ['Stock PMI632 SMB5','no qcom,qpnp-smb5 source/match in related tree','DRIVER_MISSING (inspected source); exact shipped source UNKNOWN'],
 ['Existing enabled SMB2','qcom_smbx.c: PMI8998/PM660 only','DRIVER_INCOMPATIBLE for PMI632 SMB5'],
 ['Existing enabled SMBCHG','qcom-smbchg.c: PMI8950/8994/8996 only','DRIVER_INCOMPATIBLE for PMI632 SMB5'],
 ['Stock PMI632 QG','no qcom,qpnp-qg source/match in related tree','DRIVER_MISSING (inspected source); exact shipped source UNKNOWN'],
 ['Existing PMI8994 FG','pmi8994_fg.c: PMI8994/8996 only; live symbols present','DRIVER_INCOMPATIBLE for PMI632 QG'],
 ['Stock battery-data processing','downstream stock OF_BATTERYDATA=y; current stock-compatible parser not recovered','UNKNOWN target-compatible profile/SOC stack']])+'''

Source evidence: qcom_smbx.c match table at1040; qcom-smbchg.c at1756; pmi8994_fg.c at1112; power/supply/Kconfig at1169 and Makefile map CHARGER_QCOM_SMB2 to qcom_smbx.o. Enabling an already enabled older-family driver is not a supported fix. No build/config/driver/DT mutation was made.
''')
write('LIVE_CORRELATION.md',f'''# Read-only live correlation

Same boot `{BOOT}` throughout both captures. SPMI USIDs0–3, live compatibles PM8953/PMI632, bound PMIC ADCs and temperature alarms correlate with family stock topology. Revision UNKNOWN; no raw register reads/writes were used. IRQ counters include VADC/ADC5 and PMIC temperature alarms; none is a bound SMB5/QG charger or gauge interrupt. Regulator summary and every relevant platform device/driver link are preserved in raw/00-live-baseline.txt.

Power_supply remains empty; no deferred device entries. Existing ADC data: USB input ~5.03V, battery sense~4.27V, PMI632 die ~34.5C, charger-temperature-channel value29782. The latter is not validated battery temperature. Bat-ID channel673313 is not converted to pack resistance or vendor. USB input current sense142928 is not a validated battery-current measurement. No SOC or charge status can be derived confidently from these readings alone. No USB plug/unplug, reboot, module load, ADC channel reconfiguration or charge-control experiment was performed.

No charging-safety claim can be made from the available information. Retained PMIC/bootloader state may affect charging, but it was not audited at register level. Existing Linux USB dummy extcon state USB=1 is not physical power-supply online evidence.

Normal ADC sysfs reads may ask the already bound ADC driver to perform a conversion. They are read-only from the operator's perspective and do not change charging settings, safety policy, calibration, or DT. Display, GPU, touchscreen, and audio paths were neither modified nor retested. Final boot/DTB/kernel/initramfs/extlinux/module hashes exactly match the initial capture.
''')
write('FIRST_BLOCKER.md','''# First blocker: CHARGER_DT_MISSING

Confidence: high for current Linux DT diagnosis. The reviewed boot and live DT have PM8953/PMI632 SPMI parents and ADCs, but no charger node/compatible anywhere. No charger platform child exists; power_supply is empty; no charger probe failure/deferred dependency was reported. Thus the first hardware-description layer is missing before a charger can be probed.

The current tree also lacks QG and battery profiles, and audited older-family drivers do not match stock PMI632 SMB5/QG. These observations constrain the future design; no speculative fix chain was undertaken. Final classification remains CHARGER_DT_MISSING, not KERNEL_CONFIG_MISSING or a claimed successful DT-only remedy.

Stock X505L SDM429 evidence supports SMB5/QG at PMI632 USID2, but exact X505X GPIOs, profile, safety policy and pack ID remain unvalidated. No X505L-only data can be applied on the strength of shared SoC/board tuples.

Stop condition reached. No patch created, build, deployment, reboot or charging-policy change.
''')
write('NEXT_ACTION.md','''# One next action: VARIANT_IDENTIFICATION_REQUIRED

Recover exact TB-X505X Android stock power DT/DTBO and battery-ID/profile-selection evidence, then compare only the PMI632 SMB5/QG, GPIO/USB path and battery-data subtrees with the preserved X505L candidates. This is the smallest evidence step needed before adopting any charger setting/profile or planning a port. Prefer existing exact-device artifacts or an exact X505X firmware/source package whose product/SKU identity can be verified; do not reboot/flash the tablet to obtain it in this first pass.

Completion criterion: exact target identifiers plus validated PMI632 charger/gauge topology, stock battery selector/profile applicability, and safety-policy provenance. Shared Qualcomm SoC ID0x162 and board8/2 alone are insufficient. A future implementation also needs a proper PMI632-compatible driver design; renaming the compatible to an enabled SMB2/PMI8994 driver is invalid.

Patch prepared: none. There is no safe simple enable-node patch because the charger/QG nodes are absent, enabled nearby drivers use incompatible hardware layouts, and target battery parameters remain unvalidated. Any later patch must stay within power-management scope and retain the working display/GPU stack. Deployment/reboot require separate authorization after review.
''')
write('00-SUMMARY.md',f'''# Battery bring-up 01: CHARGER_DT_MISSING

First investigation pass complete. No patch, rebuild, reboot, module loading, deployment, charger-current/voltage/thermal/profile change, or display/GPU modification. Capture time: 2026-10-05 23:36–23:40 Europe/Istanbul; boot `{BOOT}` is still the third verified display baseline boot.

| Finding | Result |
| --- | --- |
| PMICs | PM8953 USIDs0/1; PMI632 USIDs2/3, confirmed by target live DT/bound SPMI topology; silicon revision unavailable |
| SPMI | spmi-0, controller0x0200f000, qcom,spmi-pmic-arb v2; four USID devices |
| power_supply | Empty; no battery/USB/mains supplies or uevents; SOC/status/current/battery temperature unavailable |
| Charger in family stock | PMI632 SMB5, qcom,qpnp-smb5; CONFIG_QPNP_SMB5=y, qpnp-smb5.c driver family |
| Gauge in family stock | PMI632 QG, qcom,qpnp-qg at0x4800 + SDAM0xb100; CONFIG_QPNP_QG=y, qpnp-qg.c driver family |
| Profiles | Full ATL/Sunwoda4850 LUTs recovered, 56/21kohm ID; X505L_ONLY availability, target applicability unvalidated |
| Variant confidence | Matching PMIC/SoC/board-family evidence; SAME_FAMILY_LIKELY topology, VARIANT_SPECIFIC GPIO/safety settings; no exact X505X Android profile evidence |
| Current DT | Charger, QG and battery-data absent; ADCs work; VBUS/Type-C and ADC-TM nodes disabled |
| Kernel | POWER_SUPPLY/SPMI/MFD/ADCs enabled; enabled SMB2/SMBCHG/PMI8994-FG match other PMICs; no SMB5/QG match in inspected RELATED_SOURCE |
| First blocker | CHARGER_DT_MISSING, high confidence; a DT-only solution is not established |
| One next action | VARIANT_IDENTIFICATION_REQUIRED: recover exact X505X stock power/battery evidence |
| Patch | None prepared or applied |
| Charging safety | Not verified by available read-only telemetry; no safety mechanisms altered |

Normal bound ADC interfaces report USB~5.03V and battery-sense~4.27V, which do not prove charge state/SOC. Raw evidence is preserved under raw/, current/, stock/, source-audit/, and recovered/. Lossless extracted properties include exact hex, phandles, IRQs and vendor configuration. 126 stock FDTs were validated and extracted without touching original firmware. Separate overlays are not misrepresented as an applied target tree. See STOCK_POWER_INVENTORY.md for candidate selection and limitations.

Reviewed boot DTB SHA256: 4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d. Decompressed MSM/UBWC/INX hashes match the permanent manifest; final installed compressed hashes and kernel/initramfs/extlinux hashes match initial capture. The /boot/dtbs/qcom alternative differs from the active reviewed /boot DTB, as recorded; no selection was changed. Live FDT hash differs because of bootloader/runtime fixups.

All thirteen requested reports are present. FILE_SHA256SUMS covers evidence payload; EVIDENCE_SHA256.txt identifies the completed ZIP bundle. WSL startup failed with RPC errors; read-only 7-Zip VHDX/Ext access recovered related source and old target Linux DT evidence without changing WSL disk contents.
''')
print('reports written',len(groups),'profile subtree groups')
if __name__=='__main__':pass
