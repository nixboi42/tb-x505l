from pathlib import Path
import hashlib,tarfile,shutil,json
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-03'
preserved=(a/'post-probe-final-preserved.txt').read_text(encoding='utf-8')
dmesg=preserved.split('\nDMESG_BEGIN\n',1)[1].split('\nDMESG_END',1)[0]
with (a/'DMESG_FINAL.txt').open('x',encoding='utf-8') as f:f.write(dmesg+'\n')
with (a/'DMESG_TRACE_FINAL.txt').open('x',encoding='utf-8') as f:f.write('\n'.join(l for l in dmesg.splitlines() if 'TBX505X_TRACE:' in l)+'\n')
for n in ['working-state.tar.gz','post-probe-state.tar.gz','post-probe-final-state.tar.gz']:
 with tarfile.open(a/n) as t:
  assert t.getmembers()
  for m in t:
   if m.isfile():t.extractfile(m).read()
with tarfile.open(a/'post-probe-final-state.tar.gz') as t:
 for n in ['msm-insmod.rc','ubwc_config.rc','panel-inx-ili9881c-800p.rc']:
  assert t.extractfile('state/'+n).read().strip()==b'0',n
 assert t.extractfile('state/expected-boot-id').read().strip()==b'<UUID>'
src=Path.cwd()/'session-files';scripts=a/'host-scripts';scripts.mkdir()
for p in sorted(src.glob('subtract03-*')):shutil.copyfile(p,scripts/p.name)
shutil.copyfile(src/'host-display-recheck.py',scripts/'host-display-recheck.py')
shutil.copyfile(a.parent/'cleanup-regression-02/post-phy-only.patch',a/'PRIOR_POST_PHY_SUBTRACTION.patch')
working={'classification':'BISECTION_WORKING','MSM_SHA256':'0b15bb6567a51f622f28dc2cf0a65cb1d87d19010746fd31230d5838e0ea9541','package_SHA256':'62a40e3812716d58b66a9dbd5bcde3117a868bf104d6c544ad4df4aa23421144','baseline_source_archive_SHA256':'a5b0d624e5d37f493f7099980997f81124b6fe63fef2dfb3deb20f4771bb84e2','recipe':'frozen Probe-12 independent source archive + PRIOR_POST_PHY_SUBTRACTION.patch + set-a-only.patch','boot_id':'<UUID>','user_observation':'all works just as before','retained_search_half':'SET_B'}
with (a/'NEW_WORKING_SUBTRACTION_BASELINE.json').open('x') as f:json.dump(working,f,indent=2)
manifest={p.relative_to(a).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(a.rglob('*')) if p.is_file()}
with (a/'EVIDENCE_FILE_SHA256SUMS').open('x') as f:f.write(''.join(h+'  '+n+'\n' for n,h in manifest.items()))
bundle=a/'CLEANUP_REGRESSION_03_EVIDENCE.tar.gz'
with tarfile.open(bundle,'x:gz') as t:
 for n in list(manifest)+['EVIDENCE_FILE_SHA256SUMS']:t.add(a/n,arcname='cleanup-regression-03/'+n,recursive=False)
h=hashlib.sha256(bundle.read_bytes()).hexdigest()
with (a/'EVIDENCE_SHA256.txt').open('x') as f:f.write(h+'  '+bundle.name+'\n')
with tarfile.open(bundle) as t:
 assert len(t.getmembers())==len(manifest)+1
 for m in t:
  n=m.name.removeprefix('cleanup-regression-03/')
  if n in manifest:assert hashlib.sha256(t.extractfile(m).read()).hexdigest()==manifest[n],n
print('CLASSIFICATION=BISECTION_WORKING; EVIDENCE_SHA256='+h+'; BUNDLE_FILES='+str(len(manifest)+1))
