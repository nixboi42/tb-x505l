"""Verify and seal local evidence. No hardware activity, no overwrites."""
from pathlib import Path
import hashlib,json,tarfile,shutil
root=Path.cwd();parent=root/'outputs/display-freeze-01';area=parent/'cleanup-regression-01'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
assert sha(parent/'DISPLAY_ONLY_RECHECK_01_EVIDENCE.tar.gz')=='766ee963bc669d0187753e816c9eb5a82d586ce645ac7786bed9350daaeb7a30'
assert sha(parent/'known-good/display-probe-12-stock-phy.tar.gz')=='d34987185c6aca20595d0945c10fbee766d723374b465a3867ed3a266587773e'
assert sha(parent/'known-good/package/payload/modules/msm.ko')=='fcd2837c7a01ccfbb4b1f246b486ea1ed05652b48dc13726cfedb9fc46da18ba'
assert sha(parent/'build/msm.ko')=='03e6215e182195bf99d67ed5c34471b08796f45c1a9423e875bb058d09c8473a'
with tarfile.open(area/'control-tablet-state.tar.gz','r:gz') as t:
    entries={m.name:m for m in t.getmembers() if m.isfile()}
    def read(n):return t.extractfile(entries['state/'+n]).read().decode().strip()
    assert read('expected-boot-id')=='<UUID>'
    assert all(read(n)=='0' for n in ['msm-insmod.rc','ubwc_config.rc','panel-inx-ili9881c-800p.rc'])
    assert sum(n.endswith('/msm-attempted.flag') for n in entries)==1
    assert sum(n.endswith('/reboot-authorized-once.flag') for n in entries)==1
    for dep in ['drm_exec','drm_gpuvm','gpu_sched','mdt_loader','drm_display_helper']:assert read('dep-'+dep+'.rc')=='0'
helpers=area/'helpers';helpers.mkdir(exist_ok=False)
for p in (root/'session-files').glob('cleanup01-*'):
    assert not (helpers/p.name).exists();shutil.copy2(p,helpers/p.name)
versions=[]
for p in (area/'host-tooling/python-libs').glob('*.dist-info/METADATA'):
    text=p.read_text(encoding='utf-8');lines=text.splitlines()
    versions.append({key:next((l.split(': ',1)[1] for l in lines if l.startswith(key+': ')),None) for key in ['Name','Version']})
verification={'classification':'CLEANUP_REGRESSION_CONFIRMED','boot_id':'<UUID>','exact_artifacts_reverified':True,'prior_clean_evidence_unchanged':True,'one_reboot_and_one_msm_attempt':True,'insert_rcs':{'UBWC':0,'panel':0,'MSM':0},'control_state_sha256':sha(area/'control-tablet-state.tar.gz'),'sealed_continuous_log_sha256':sha(area/'control-kernel-live.txt'),'host_ssh_library_versions':versions,'excluded_from_bundle':['frozen-object-db/ (analysis copy; original verified full archive preserved independently)','host-tooling/ (disposable installed SSH dependencies; versions recorded)']}
with (area/'FINAL_LOCAL_VERIFICATION.json').open('x') as f:json.dump(verification,f,indent=2)
files=sorted(p for p in area.rglob('*') if p.is_file() and p.relative_to(area).parts[0] not in ['frozen-object-db','host-tooling'])
manifest=area/'SHA256SUMS';assert not manifest.exists()
hashes={p.relative_to(area).as_posix():sha(p) for p in files}
with manifest.open('x',encoding='utf-8',newline='\n') as f:
    for n,h in hashes.items():f.write(h+'  '+n+'\n')
files.append(manifest)
bundle=parent/'CLEANUP_REGRESSION_01_EVIDENCE.tar.gz';prefix='cleanup-regression-01'
with bundle.open('xb') as output:
    with tarfile.open(fileobj=output,mode='w:gz') as t:
        for p in files:t.add(p,arcname=prefix+'/'+p.relative_to(area).as_posix(),recursive=False)
with tarfile.open(bundle,'r:gz') as t:
    entries={m.name:m for m in t.getmembers() if m.isfile()}
    assert len(entries)==len(files)
    for p in files:
        with t.extractfile(entries[prefix+'/'+p.relative_to(area).as_posix()]) as f:
            assert hashlib.file_digest(f,'sha256').hexdigest()==sha(p),p
h=sha(bundle)
with Path(str(bundle)+'.sha256').open('x',encoding='utf-8') as f:f.write(h+'  '+bundle.name+'\n')
receipt={'bundle':str(bundle),'sha256':h,'files':len(files),'all_archived_member_hashes_verified':True}
with (parent/'CLEANUP_REGRESSION_01_EVIDENCE_RECEIPT.json').open('x') as f:json.dump(receipt,f,indent=2)
print(json.dumps(receipt,indent=2))
