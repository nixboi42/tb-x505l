import pathlib,json,re,hashlib,collections,shutil
R=pathlib.Path(__file__).resolve().parents[1];P=R.parent/'battery-driver-port-01';S=P/'source/stock'
def save(n,x):(R/'raw'/n).write_text(json.dumps(x,indent=2)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
receipt=json.loads((S/'dependency-retrieval-receipt.json').read_text())
graphs=json.loads((P/'raw/dependency-graph.json').read_text())
required={
'drivers/power/supply/qcom/pmic-voter.c':'Full generic elections and optional debug controls adapted into voter.c',
'include/linux/pmic-voter.h':'Namespaced generic vote API',
'drivers/of/of_batterydata.c':'Used get_best_profile selector only; legacy nearest-without-tolerance parser is unused',
'include/linux/of_batterydata.h':'Selector contract reference; old full BMS parser ABI not imported',
'include/linux/batterydata-lib.h':'MAX_BATT_ID_NUM=4; legacy BMS LUT types not imported',
'drivers/power/supply/qcom/qg-battery-profile.c':'Only immutable LUT parser/table descriptors; char device and ioctl implementation deferred',
'drivers/power/supply/qcom/qg-sdam.c':'Persistence transfer semantics audited; no singleton/raw-regmap import',
'drivers/power/supply/qcom/qg-sdam.h':'Persistence API/layout reference; replaced by borrowed NVMEM handle',
'drivers/power/supply/qcom/qg-reg.h':'SDAM offsets and byte lengths reference, not copied into target',
'drivers/power/supply/qcom/qg-soc.c':'Only atomic alarm callback, wake interval and cancellation ordering reference; SOC algorithms deferred',
}
rows=[]
for rec in receipt['files']:
    p=rec['path'];assert sha(S/p)==rec['sha256'],p
    smb=p in graphs['SMB5']['build_sources'] or p in graphs['SMB5']['header_closure']
    qg=p in graphs['QG']['build_sources'] or p in graphs['QG']['header_closure']
    if p in required:c='PHASE_A_REQUIRED';reason=required[p]
    elif p.startswith(('drivers/usb/','drivers/hwmon/','drivers/platform/msm/')) or 'msm_usb' in p or 'usb_bam' in p or 'usb_notify' in p:
        c='LATER_POLICY';reason='ADC/revision/board USB provider adaptation belongs to later hardware/policy phases'
    elif p.startswith(('drivers/power/supply/qcom/','include/uapi/linux/qg','include/linux/qg')) and qg and not smb:
        c='QG_ONLY';reason='Gauge algorithms, consumer UAPI or hardware-specific types; not in Phase A'
    elif p.startswith('drivers/power/supply/qcom/') and smb:
        c='SMB5_ONLY';reason='Charger/master/JEITA/flash policy or hardware-specific types; not in Phase A'
    elif '/qg-' in p or '/fg-alg' in p or 'qpnp-qg' in p:
        c='QG_ONLY';reason='Gauge consumer-specific definitions; not imported'
    else:c='UNUSED';reason='Generic donor kernel header or unrelated driver/config; use current APIs instead of donor copies'
    rows.append(dict(path=p,sha256=rec['sha256'],size=rec['size'],classification=c,reason=reason))
save('donor-classification.json',dict(commit=receipt['commit'],files=rows,counts=dict(collections.Counter(x['classification'] for x in rows))))
stage=R/'staging/donor';stage.mkdir(parents=True,exist_ok=True)
for rel in required:
    p=stage/rel;p.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(S/rel,p)
props=json.loads((P/'raw/power-supply-property-inventory.json').read_text())
meta={}
def add(cls,names,reason):
    for n in names.split():
        assert n not in meta,n
        meta[n]=(cls,reason)
add('PUBLIC_STANDARD_EQUIVALENT_EXISTS','RESISTANCE',
    'Donor QG reads SDAM RBAT mOhm and multiplies by 1000; current INTERNAL_RESISTANCE is microOhm. Use the standard read attribute in the later gauge, retaining error status separately. No Phase-A property mapping needed.')
add('QUALCOMM_PRIVATE_REQUIRED_INTERNAL','CHARGE_DONE CHARGING_ENABLED DEBUG_BATTERY RESISTANCE_ID RECHARGE_SOC',
    'Cross charger/gauge or JEITA state/control; use unit-explicit typed per-device operations later. Charging enable is not equivalent to CHARGE_BEHAVIOUR; recharge SOC writes toggle charger state and are not a generic threshold assignment.')
add('QUALCOMM_PRIVATE_EXPOSED_USERSPACE','BATTERY_TYPE CYCLE_COUNTS ESR_ACTUAL ESR_NOMINAL SOH',
    'Donor exports private gauge data to userspace. Preserve recovered donor property ordinals as evidence, not live enum IDs. ESR/SOH writes and -EINVAL sentinel require a separate later userspace/control contract; standard STATE_OF_HEALTH is read-only 0..100 and cannot replace the entire SOH get/set ABI. A profile label is not automatically MODEL_NAME.')
add('QG_ONLY','BATT_FULL_CURRENT BATT_PROFILE_VERSION RESISTANCE_CAPACITIVE RESISTANCE_NOW SOC_REPORTING_READY',
    'Gauge-specific value/readiness semantics; defer to QG phase. QG termination current is distinct from charger termination current; never alias the two.')
add('UNUSED_FOR_TBX505X','SYSTEM_TEMP_LEVEL',
    'Only an orphan property_is_writeable case in inspected SMB5; not in its descriptor or get/set dispatch. Functional thermal level already uses CHARGE_CONTROL_LIMIT/MAX. Do not recreate a dead vendor enum solely for this case.')
add('POLICY_ONLY','CTM_CURRENT_MAX DP_DM HVDCP_OPTI_ALLOWED MOISTURE_DETECTED PD_ACTIVE PD_CURRENT_MAX PD_IN_HARD_RESET PD_USB_SUSPEND_SUPPORTED PD_VOLTAGE_MAX PD_VOLTAGE_MIN PR_SWAP QC_OPTI_DISABLE TYPEC_CC_ORIENTATION TYPEC_MODE TYPEC_POWER_ROLE SET_SHIP_MODE',
    'USB/connector/HVDCP/PD/shipping policy; defer and audit actual board support. These are not required common-library interfaces. No claim that all such features are absent from hardware.')
add('SMB5_ONLY','BATTERY_CHARGING_ENABLED BOOST_CURRENT BUCK_FREQ CONNECTOR_TYPE DIE_HEALTH FCC_DELTA FCC_STEPPER_ENABLE FLASH_ACTIVE FLASH_TRIGGER HW_CURRENT_MAX INPUT_CURRENT_LIMITED INPUT_CURRENT_NOW INPUT_CURRENT_SETTLED INPUT_SUSPEND INPUT_VOLTAGE_SETTLED MIN_ICL PARALLEL_BATFET_MODE PARALLEL_DISABLE PARALLEL_FCC_MAX PARALLEL_MODE PE_START REAL_TYPE SDP_CURRENT_MAX STEP_CHARGING_ENABLED SW_JEITA_ENABLED RERUN_AICL',
    'Charger/master-only control or telemetry. Defer until SMB5/master callbacks are introduced; detected/settled input is not the standard configured limit, and parallel/flash state is not a generic common property.')
header=(S/'include/linux/power_supply.h').read_text()
enum=header.split('enum power_supply_property {',1)[1].split('};',1)[0]
ordinal={n:i for i,n in enumerate(re.findall(r'\bPOWER_SUPPLY_PROP_[A-Z0-9_]+\b',enum))}
missing=[]
for x in props:
    if x['current_header_present']:continue
    name=x['symbol'].removeprefix('POWER_SUPPLY_PROP_')
    assert name in meta,name
    cls,reason=meta[name]
    missing.append(dict(symbol=x['symbol'],classification=cls,reason=reason,
                        donor_ordinal=ordinal[x['symbol']],references=x['references'],phase_a_addition=False))
assert len(missing)==len(meta)==59,(len(missing),len(meta))
save('power-supply-classification.json',dict(properties=missing,counts=dict(collections.Counter(x['classification'] for x in missing)),
    additions=dict(global_enum=0,private_enum=0,aliases=0,core_changes=0),strategy='No power_supply consumer in Phase A; defer typed private operations and userspace ABI to the actual drivers'))
print('Frozen donor files:',len(rows),'Property classifications:',len(missing))
