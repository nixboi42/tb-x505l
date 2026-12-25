import pathlib,hashlib,json,re,zipfile
R=pathlib.Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
I=json.loads((R/'raw/implementation-receipt.json').read_text())
required=['00-SUMMARY.md','WORKTREE.md','PHASE_A_FILES.md','VOTABLE_PORT.md','POWER_SUPPLY_COMPAT.md',
'BATTERY_DATA_PORT.md','SDAM_COMPAT.md','API_ADAPTATIONS.md','KCONFIG_KBUILD.md','SYMBOL_CLOSURE.md',
'COMPILE_LOG.md','TESTS.md','REMAINING_DEPENDENCIES.md','NEXT_ACTION.md']
assert all((R/n).is_file() for n in required)
for f in I['source_files']:assert sha(R/'source'/f['path'])==f['sha256']
for n in ['voter.c','battery-data.c']:
    assert sha(R/'tests'/n)==sha(R/'source/drivers/power/supply/qcom-battery-common'/n)
for n in ['qcom-battery-voter.h','qcom-battery-data.h']:
    assert sha(R/'tests/linux'/n)==sha(R/'source/include/linux'/n)
assert sha(R/'build/qcom-battery-common.ko')==I['module_sha256']
assert sha(R/'patches/0001-qcom-battery-phase-a-common.patch')==I['patch_sha256']
assert sha(R/'build/phase-a.config')==I['config_sha256']
assert sha(R/'SOURCE_SHA256SUMS')==I['source_manifest_sha256']
def cfg(n):
    vals={}
    for l in (R/'build'/n).read_text().splitlines():
        m=re.match(r'(CONFIG_\w+)=(.*)',l)
        if m:vals[m[1]]=m[2]
        m=re.match(r'# (CONFIG_\w+) is not set',l)
        if m:vals[m[1]]='n'
    return vals
a,b=cfg('accepted.config'),cfg('phase-a.config')
diff={k:[a.get(k),b.get(k)] for k in a.keys()|b.keys() if a.get(k)!=b.get(k)}
assert diff=={'CONFIG_QCOM_BATTERY_COMMON':[None,'m']},diff
log=(R/'build/03-compile-5.log').read_text()
assert all('CC [M]  '+n+'.o' in log for n in ['voter','battery-data','sdam','pm'])
assert 'MODPOST' in log and 'BTF [M]' in log
for n in ['01-olddefconfig.log','02-prepare.log','03-compile-5.log','04-btf-base.log']:
    assert not re.search(r'warning:|error:|failed|Error [1-9]',(R/'build'/n).read_text(),re.I),n
assert 'vermagic=7.1.3-msm89x7 SMP' in (R/'build/modinfo.txt').read_text()
assert 'PASS: 21306 assertions' in (R/'tests/run.log').read_text()
assert all(x['pass'] for x in json.loads((R/'raw/prior-phase-integrity.json').read_text()))
patch=(R/'patches/0001-qcom-battery-phase-a-common.patch').read_text()
targets=re.findall(r'^diff --git a/(.+) b/(.+)$',patch,re.M)
assert len(targets)==12 and all(a==b and not re.search(r'boot/dts|gpu|display|initramfs|qpnp-(smb5|qg)\.c',a) for a,b in targets)
closure=json.loads((R/'raw/compiler-symbol-closure.json').read_text())
assert not closure['unresolved'] and len(closure['imports'])==51 and len(closure['exports'])==25
result=dict(result='PASS',classification='PHASE_A_COMPILE_COMPLETE',required_reports=14,source_files=12,
            clean_compile=True,compiler_warnings=0,config_changes=diff,unresolved=0,imports=51,exports=25,
            host_assertions=21306,phase_a_patch_count=1,no_hardware_actions=True,permanent_source_unchanged=True,
            patch_scope_and_byte_checks=True,prior_phase_manifests_unchanged=True)
(R/'VERIFICATION.json').write_text(json.dumps(result,indent=2)+'\n')
excluded={'FILE_SHA256SUMS','EVIDENCE_SHA256.txt','BATTERY_DRIVER_PORT_02_PHASE_A.zip'}
files=sorted(p for p in R.rglob('*') if p.is_file() and p.name not in excluded and '__pycache__' not in p.parts)
(R/'BUNDLE_CONTENTS.md').write_text('# Phase-A evidence bundle\n\nIncludes the 14 reports, exact Phase-A patch and source mirrors, frozen donor references/classifications, accepted/config/build logs, module/ELF/BTF/symbol evidence, tested production-code copies, raw stock test fixture, sanitizer host binary/logs, provenance and scripts. No hardware deployment scripts or tablet credentials are included. Linux source worktree is recorded separately in WORKTREE.md; the full kernel is identified by its baseline archive hash rather than duplicated here.\n')
files=sorted(p for p in R.rglob('*') if p.is_file() and p.name not in excluded and '__pycache__' not in p.parts)
(R/'FILE_SHA256SUMS').write_text(''.join(sha(p)+'  '+p.relative_to(R).as_posix()+'\n' for p in files))
bundle=R/'BATTERY_DRIVER_PORT_02_PHASE_A.zip'
with zipfile.ZipFile(bundle,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in files+[R/'FILE_SHA256SUMS']:z.write(p,p.relative_to(R).as_posix())
with zipfile.ZipFile(bundle) as z:assert z.testzip() is None
bundle_hash=sha(bundle)
(R/'EVIDENCE_SHA256.txt').write_text(bundle_hash+'  '+bundle.name+'\n')
print(json.dumps(dict(**result,bundle_sha256=bundle_hash,bundle_bytes=bundle.stat().st_size,manifest_files=len(files)),indent=2))
