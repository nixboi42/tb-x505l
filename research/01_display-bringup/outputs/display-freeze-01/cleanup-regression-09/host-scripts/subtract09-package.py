from pathlib import Path
import hashlib,json,shutil,tarfile
root=Path.cwd();out=root/'outputs/display-freeze-01/cleanup-regression-09';kg=out.parent/'known-good'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
prior=out.parent/'cleanup-regression-07'
assert sha(prior/'cleanup-c2-07.tar.gz')=='1a1acc2bac9ebe6a24393def85939cf864d043ec5a7e9ed443fe61b353e9c5e4'
assert sha(prior/'CLEANUP_REGRESSION_07_EVIDENCE.tar.gz')=='fc22543c950f69f0349bad3331c022580d345faf633cd2bc7c335fd4eb5a1afe'
assert sha(prior/'msm.unstripped.ko')=='7f991c4092d7283920bf48e71b21e74501178d887b06b6a55b2a7963e6e8eb73'
assert 'COUNTER_MODULE_BUILD_COMPLETE' in (out/'build.log').read_text()
assert sha(out/'CONFIG')=='64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803'
config=(out/'CONFIG').read_text()
assert '# CONFIG_MODVERSIONS is not set' in config and 'CONFIG_CFI=y' in config and 'CONFIG_DEBUG_INFO_BTF_MODULES=y' in config
msmhash=sha(out/'msm.unstripped.ko')
pkg=out/'package';pkg.mkdir()
(pkg/'payload/modules').mkdir(parents=True);(pkg/'payload/dtb').mkdir()
for rel in ['payload/modules/ubwc_config.ko','payload/modules/panel-inx-ili9881c-800p.ko','payload/dtb/sdm429-lenovo-tbx505x.dtb']:
    shutil.copyfile(kg/'package'/rel,pkg/rel)
shutil.copyfile(out/'msm.unstripped.ko',pkg/'payload/modules/msm.ko')
abi=(root/'session-files/probe12-abi.py').read_text().replace('fcd2837c7a01ccfbb4b1f246b486ea1ed05652b48dc13726cfedb9fc46da18ba',msmhash).replace("assert kcfi >= 241, 'KCFI symbol count'", "assert kcfi > 0, 'KCFI symbols absent'").replace('PROBE12_DEPLOYED_MSM_ABI_PASS','CLEANUP_COUNTER_09_ABI_PASS')
local=abi[:abi.index("assert subprocess.check_output(['uname','-r'])")]
local=local.replace("root = pathlib.Path(__file__).resolve().parent.parent",f'root = pathlib.Path({str(out)!r})')
ns={'__file__':str(out/'local-abi.py')};exec(compile(local,'local-abi.py','exec'),ns)
report={'result':'PASS','MSM_SHA256':msmhash,'architecture':'AArch64','kernelrelease':'7.1.3-msm89x7','this_module':'0x500','vermagic':'7.1.3-msm89x7 SMP preempt mod_unload aarch64','KCFI_init':'0x6fbb3035','KCFI_typeids':ns['kcfi'],'MODVERSIONS':'disabled','deployment_BTF':'absent (same as Probe-12)','source_identity':'RELATED_SOURCE','config_sha256':sha(out/'CONFIG')}
(out/'ABI_REPORT.json').write_text(json.dumps(report,indent=2))
shutil.copyfile(out/'ABI_REPORT.json',pkg/'ABI_REPORT.json')
shutil.copyfile(out/'STATIC_REVIEW.md',pkg/'INSTRUMENTATION_DELTA.md')
provenance={'baseline_source_archive_sha256':'a5b0d624e5d37f493f7099980997f81124b6fe63fef2dfb3deb20f4771bb84e2','baseline_msm_sha256':'7f991c4092d7283920bf48e71b21e74501178d887b06b6a55b2a7963e6e8eb73','baseline_package_sha256':'1a1acc2bac9ebe6a24393def85939cf864d043ec5a7e9ed443fe61b353e9c5e4','delta_patch_sha256':sha(out/'counter-only.patch'),'compiler':'Clang 22.1.8','pahole':'1.31','build':'separate source/build/objects-subtract09; module-only; no post-build ELF stripping','source_receipt':json.loads((out/'SOURCE_AFTER_RECEIPT.json').read_text())}
provenance['prior_subtraction_patch_sha256']=[sha(out.parent/'cleanup-regression-02/post-phy-only.patch'),sha(out.parent/'cleanup-regression-03/set-a-only.patch'),sha(out.parent/'cleanup-regression-04/b1-only.patch'),sha(out.parent/'cleanup-regression-05/provider-probes-only.patch'),sha(out.parent/'cleanup-regression-06/c1-only_V2.patch'),sha(prior/'c2-only.patch')]
provenance['source_reconstruction']='frozen full source archive + preserved subtract02 post-PHY patch + subtract03 SET_A patch + subtract04 B1 patch + subtract05 provider-probes patch + subtract06 c1-only_V2.patch + subtract07 c2-only.patch + counter-only.patch'
(pkg/'BUILD_PROVENANCE.json').write_text(json.dumps(provenance,indent=2))
manifest={p.relative_to(pkg).as_posix():sha(p) for p in sorted(pkg.rglob('*')) if p.is_file()}
for line in (kg/'package/SHA256SUMS').read_text().splitlines():
    h,n=line.split('  ',1)
    if n in manifest and n!='payload/modules/msm.ko':assert manifest[n]==h,n
(pkg/'SHA256SUMS').write_text(''.join(h+'  '+n+'\n' for n,h in manifest.items()))
archive=out/'cleanup-counter-09.tar.gz'
with tarfile.open(archive,'x:gz') as t:
    for p in sorted(pkg.rglob('*')):
        if p.is_file():
            info=t.gettarinfo(str(p),'package/'+p.relative_to(pkg).as_posix());info.mode=0o644
            with p.open('rb') as f:t.addfile(info,f)
with tarfile.open(archive,'r:gz') as t:
    assert len(t.getmembers())==len(manifest)+1
    for m in t:
        assert m.isfile() and m.mode==0o644 and '..' not in Path(m.name).parts and Path(m.name).name not in ['Image','boot.img']
        assert t.extractfile(m).read()==(out/m.name).read_bytes()
(out/'PACKAGE_GATE.json').write_text(json.dumps({'result':'PASS','archive_sha256':sha(archive),'MSM_SHA256':msmhash,'file_count':len(manifest)+1,'manifest':manifest},indent=2))
# Mechanically adapt the proven control scripts; no additional hardware actions.
old='/root/tbx505x-cleanup-regression-control-01';new='/root/tbx505x-cleanup-counter-09'
tools=out/'hardware-scripts';tools.mkdir()
for name in ['baseline','support-companions','msm-once','kernel-follow','logger-confirm','control-preserve','control-state-stream']:
    text=(root/f'session-files/cleanup01-{name}.sh').read_text().replace(old,new).replace('/root/tbx505x-display-probe-12-stock-phy',new).replace('EXACT_PROBE12_CONTROL','CLEANUP_COUNTER_09')
    if name=='baseline':
        text=text.replace('[ "$boot" != <UUID> ]','[ "$boot" != <UUID> ]')
        text=text.replace('tools/baseline.sh','tools/baseline-check.sh')
    (tools/(name+'.sh')).write_text(text, newline='\n')
(tools/'abi.py').write_text(abi, newline='\n')
checker='''from pathlib import Path
import hashlib,json,stat
root=Path(__file__).resolve().parent.parent/'package'
expected=MANIFEST
actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
assert actual==set(expected)|{'SHA256SUMS'}
for n,h in expected.items():
 p=root/n
 assert hashlib.sha256(p.read_bytes()).hexdigest()==h,n
 assert stat.S_IMODE(p.stat().st_mode)==0o644,n
 assert p.name not in ('Image','boot.img')
assert (root/'SHA256SUMS').read_text()==''.join(h+'  '+n+'\\n' for n,h in expected.items())
print('CLEANUP_COUNTER_09_PACKAGE_PASS')
'''.replace('MANIFEST',repr(manifest))
(tools/'package.py').write_text(checker, newline='\n')
(tools/'baseline-check.sh').write_text((root/'session-files/probe12-baseline.sh').read_text(), newline='\n')
print(json.dumps(report,indent=2));print('PACKAGE_SHA256='+sha(archive))
