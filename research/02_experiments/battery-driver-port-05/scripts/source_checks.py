"""Report characterization PASS separately from unmet production obligations (FAIL)."""
import pathlib,json,re,hashlib,sys
R=pathlib.Path(__file__).resolve().parents[1]
Q=R/'raw/donor/qcom'
lib=(Q/'smb5-lib.c').read_text();main=(Q/'qpnp-smb5.c').read_text();batt=(Q/'battery.c').read_text()
voter=(Q/'pmic-voter.c').read_text();peer=(R/'raw/donor/smb1355-charger.c').read_text()
target=(R/'raw/target/drivers/power/supply/qcom-battery-common/voter.c').read_text()
counts=json.loads((R/'queries/inventory-counts.json').read_text());checks=[]
def check(name,passed,evidence,kind='CHARACTERIZATION'):
    checks.append(dict(name=name,result='PASS' if passed else 'FAIL',kind=kind,evidence=evidence))
check('Captured sources match receipt',all(hashlib.sha256((R/x['saved']).read_bytes()).hexdigest()==x['sha256'] for x in json.loads((R/'raw/source-receipt.json').read_text()) if 'saved' in x),'raw/source-receipt.json')
check('Primary numeric writer sites each one',counts['primary_numeric_sites']==dict(usb_icl=1,fcc=1,fv=1),'queries/inventory-counts.json')
check('Three command enable sites / one input suspend site',counts['primary_enable_sites']==3 and counts['primary_suspend_sites']==1,'queries/writers.json')
check('INT_MAX skips numeric programming',bool(re.search(r'if \(icl_ua == INT_MAX\)\s*goto set_mode;',lib)),'smb5-lib.c:1079')
check('Soft JEITA direct off/on',lib.count('smblib_write(chg, CHARGING_ENABLE_CMD_REG')==2,'smb5-lib.c:2804,2810')
check('No-vote sentinel differs from comment','if (*eff_id == -EINVAL)\n\t\t*eff_res = -EINVAL;' in voter,'pmic-voter.c:116-117')
check('USB callback converts NULL to INT_MAX','if (client == NULL)\n\t\ticl_ua = INT_MAX;' in batt,'battery.c:872-873')
check('USB final setter result discarded','power_supply_set_property(chip->main_psy,\n\t\t\tPOWER_SUPPLY_PROP_CURRENT_MAX,\n\t\t\t&pval);' in batt,'battery.c:921')
check('Master has no PM ops',not re.search(r'\.pm\s*=',main),'qpnp-smb5.c platform_driver initializer')
check('Peer VOLTAGE_MAX means OV',bool(re.search(r'case POWER_SUPPLY_PROP_VOLTAGE_MAX:\s*rc = smb1355_set_charge_param\(chip, &chip->param.ov',peer)),'smb1355-charger.c:825')
check('Peer enables before ICL',peer.index('smb1355_set_parallel_charging(chip, false)',peer.index('static int smb1355_set_current_max'))<peer.index('&chip->param.usb_icl, curr'),'smb1355-charger.c:786-791')
check('Unbounded slave_pct assignment','chip->slave_pct = val;' in batt and 'val > 100' not in batt,'battery.c:306; kstrtoul -> int without range validation')
check('Target also retains force callback','force_active_set' in target and 'votable->force_val,' in target,'target voter.c; force_active mode0444, callback/fops remain')
check('Native generic regmap debug writes excluded','#undef REGMAP_ALLOW_WRITE_DEBUGFS' in (R/'raw/target/drivers/base/regmap/regmap-debugfs.c').read_text(),'regmap-debugfs.c:294')
nodes=json.loads((R/'raw/stock/candidate-019.json').read_text());enabled=[n for n in nodes if n['properties'].get('compatible',{}).get('value')=='"qcom,smb1355"' and n['properties'].get('status',{}).get('value')=='"ok"']
check('Selected overlay describes two enabled peers',len(enabled)==2,'candidate-019.json fragment@36')
obligations=[
('Every production writer exclusively guarded',False,'Generic full/masked/bulk wrappers unrestricted; external MFD/SPMI owners not globally excluded'),
('Every raw bypass closed',False,'Soft-JEITA direct enable and input/mode writes lack transaction/readback'),
('Every mode ends at bounded committed policy',False,'INT_MAX unsuspend, unplug restoration, role routing, watchdog, PM no transaction'),
('Every sentinel bounded before election/arithmetic',False,'INT_MAX/no-vote branch; negative FCC/FV retained; u32 force conversions and unbounded slave_pct'),
('No 3A default can reach hardware',False,'Exact donor test accepts3A; preserved hw_max_icl=3A -> HW_LIMIT -> main setter'),
('No alternate >2A FCC request',False,'Main property descriptor3A; secondary descriptor6A; aggregate unclosed'),
('No alternate >4.4V FV request',False,'Main property descriptor4.8V; exact donor INT_MAX test'),
('Early safe physical inhibit proven',False,'Bits known, physical stop/ordering/peer/pogo acknowledgements undocumented'),
('Aggregate parallel bound proven',False,'Two descriptions; unbounded percent, arithmetic and independently enabled peer'),
('Pogo electrical ownership proven',False,'GPIO description/policy exists; no schematic/independent limiter/concurrent input proof'),
('Hard USB invariant integrated',False,'No guarded SMB5 consumer exists in Phase B'),
('Hard FCC invariant integrated',False,'No guarded SMB5 consumer exists in Phase B'),
('Hard FV invariant integrated',False,'No guarded SMB5 consumer exists in Phase B')]
for name,result,evidence in obligations:check(name,result,evidence,'PRODUCTION_SAFETY_OBLIGATION')
result=dict(checks=checks,characterization_pass=sum(x['result']=='PASS' and x['kind']=='CHARACTERIZATION' for x in checks),
            production_fail=sum(x['result']=='FAIL' and x['kind']=='PRODUCTION_SAFETY_OBLIGATION' for x in checks),
            resume_gate='CLOSED',classification='MULTIPLE_OWNERSHIP_GAPS_REMAIN',exit_contract='2 = expected unmet production obligations; 1 = characterization mismatch')
(R/'tests/source-checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='checks'},indent=2))
sys.exit(1 if any(x['result']=='FAIL' and x['kind']=='CHARACTERIZATION' for x in checks) else 2)
