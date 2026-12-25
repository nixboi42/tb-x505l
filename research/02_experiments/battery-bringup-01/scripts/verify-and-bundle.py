"""Verify immutable evidence, baseline preservation, and build a checked ZIP."""
import hashlib, importlib.util, json, pathlib, re, zipfile
R=pathlib.Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('fdt_evidence',R/'scripts/fdt-evidence.py')
fdt=importlib.util.module_from_spec(spec);spec.loader.exec_module(fdt)
def sha(b):return hashlib.sha256(b).hexdigest()
def write(p,s): (R/p).write_text(s,encoding='utf-8')
old=list((R/'recovered').rglob('stock-active-sdm429-lenovo-tbx505x.dtb'))
assert len(old)==1
old_info=fdt.save(old[0].read_bytes(),R/'current/older-target-linux-baseline')
assert 'lenovo,tbx505x' in old_info['identity']['compatible']
placeholder=R/'source-audit/home/user/tbx505x/src/msm89x7-linux/drivers/power/supply/smb1360-driver.c'
if placeholder.exists():
    assert placeholder.stat().st_size==0
    placeholder.unlink()
write('source-audit/PROVENANCE.md','''# Source audit provenance

Read-only 7-Zip extraction from stopped Debian WSL ext4.vhdx, original source /home/user/tbx505x/src/msm89x7-linux. Version7.1.3, branch hw/display-probe-02. RELATED_SOURCE only; exact shipped kernel source identity is not proven. Extracted power/supply source and target/PMI632 DT source are evidence copies, not working-tree edits.

The SMB1360 symlink smb1360-driver.c could not be materialized by Windows (7-Zip exit1); its empty extraction placeholder was removed. Ordinary smb1360.c remains preserved. This unrelated symlink does not affect the SMB5/QG source-match search. Source extraction log is under raw/.
''')
required=['00-SUMMARY','CURRENT_POWER_STATE','PMIC_ID','STOCK_POWER_INVENTORY','STOCK_PMIC_TREE','CHARGER','FUEL_GAUGE','BATTERY_PROFILE','STOCK_VS_CURRENT_POWER','KERNEL_SUPPORT','LIVE_CORRELATION','FIRST_BLOCKER','NEXT_ACTION']
assert all((R/(p+'.md')).is_file() for p in required)
initial=(R/'raw/00-live-baseline.txt').read_text(encoding='utf-8')
final=(R/'raw/02-live-driver-audit.txt').read_text(encoding='utf-8')
boot='<UUID>'
assert initial.count(boot)>=2 and final.count(boot)>=2
assert 'POWER_SUPPLY_DIRECTORY\ntotal 0\n' in initial
def hashes(txt):return {p:d for d,p in re.findall(r'^([0-9a-f]{64})  (/[^\n]+)$',txt,re.M)}
ih,fh=hashes(initial),hashes(final)
assert len(fh)==7 and all(ih[p]==d for p,d in fh.items())
assert sha((R/'current/reviewed-boot.dtb').read_bytes())==ih['/boot/sdm429-lenovo-tbx505x.dtb']
assert sha((R/'current/live.dtb').read_bytes())==ih['/sys/firmware/fdt']
live=json.loads((R/'current/live.json').read_text(encoding='utf-8'))
review=json.loads((R/'current/reviewed-boot.json').read_text(encoding='utf-8'))
def power(ns):return [n for n in ns if 'spmi@' in n['path'] or n['path'].startswith('/thermal-zones') or 'regulator' in n['path']]
assert power(live)==power(review), 'live power tree unexpectedly differs from reviewed boot tree'
assert not any(any(k in n['properties'].get('compatible',{}).get('value','').lower() for k in ['smb5','qpnp-qg','-charger','-fg','-bms']) for n in live)
assert re.search(r'^CONFIG_POWER_SUPPLY=y$',(R/'current/live.config').read_text(),re.M)
profiles=json.loads((R/'stock/battery-profile-inventory.json').read_text())
assert len(profiles)==9 and all(p['label'] in ['EXACT_TARGET_CONFIRMED','X505L_ONLY','FAMILY_COMMON','UNKNOWN'] for p in profiles)
assert sum(p['label']=='X505L_ONLY' for p in profiles)==2
source_hashes=json.loads((R/'stock/source-sha256.json').read_text())
for name,digest in source_hashes.items():assert sha((fdt.STOCK/name).read_bytes())==digest
cs=json.loads((R/'dt-candidates.json').read_text())
for c in cs:
    b=(R/(c['artifact']+'.dtb')).read_bytes();assert sha(b)==c['sha256']; fdt.parse(b)
receipt={'result':'PASS','required_reports':len(required),'live_boot_unchanged':boot,'unchanged_live_file_hashes':fh,'reviewed_boot_dtb_sha256':sha((R/'current/reviewed-boot.dtb').read_bytes()),'live_fdt_sha256':sha((R/'current/live.dtb').read_bytes()),'live_vs_reviewed_power_properties':'identical','validated_FDTs':len(cs),'stock_FDTs':sum(c['source'].endswith('.img') for c in cs),'stock_original_image_hashes_rechecked':source_hashes,'older_target_linux_baseline':old_info,'profile_groups':len(profiles),'patch_prepared':False,'deployed':False,'rebooted':False,'display_gpu_changed':False,'stock_safety_values_applied':False}
write('raw/VERIFICATION.json',json.dumps(receipt,indent=2)+'\n')
# Archive excludes itself and its external digest receipt to avoid circular hashes.
bundle=R/'BATTERY_BRINGUP_01_EVIDENCE.zip'
exclude={bundle,R/'EVIDENCE_SHA256.txt',R/'FILE_SHA256SUMS'}
files=sorted(p for p in R.rglob('*') if p.is_file() and p not in exclude and '__pycache__' not in p.parts)
manifest={p.relative_to(R).as_posix():sha(p.read_bytes()) for p in files}
write('FILE_SHA256SUMS',''.join(d+'  '+p+'\n' for p,d in manifest.items()))
with zipfile.ZipFile(bundle,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in files+[R/'FILE_SHA256SUMS']:z.write(p,'battery-bringup-01/'+p.relative_to(R).as_posix())
with zipfile.ZipFile(bundle) as z:
    assert z.testzip() is None
    for p,d in manifest.items():assert sha(z.read('battery-bringup-01/'+p))==d
    assert z.read('battery-bringup-01/FILE_SHA256SUMS')==(R/'FILE_SHA256SUMS').read_bytes()
digest=sha(bundle.read_bytes())
write('EVIDENCE_SHA256.txt',digest+'  '+bundle.name+'\n')
print(json.dumps({'result':'PASS','reports':len(required),'payload_files':len(files),'bundle_bytes':bundle.stat().st_size,'sha256':digest,'unchanged_live_files':len(fh)},indent=2))
