from pathlib import Path
import hashlib,tarfile,shutil,json
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-06'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
analysis=json.loads((a/'TRACE_ANALYSIS.json').read_text())
decision=json.loads((a/'DECISION.json').read_text())
assert decision['classification'] in ['C1_NOT_CAUSAL_AS_A_GROUP','C1_CONTAINS_CAUSAL_BEHAVIOR','C1_CONTRIBUTES','EXPERIMENT_INVALID','DIFFERENT_FAILURE']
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
 rcs={n:t.extractfile('state/'+n).read().decode().strip() for n in ['msm-insmod.rc','ubwc_config.rc','panel-inx-ili9881c-800p.rc']}
 assert t.extractfile('state/expected-boot-id').read().decode().strip()==analysis['fresh_boot_id']
 if decision['classification']=='C1_NOT_CAUSAL_AS_A_GROUP':assert set(rcs.values())=={'0'}
src=Path.cwd()/'session-files';scripts=a/'host-scripts';scripts.mkdir()
for p in sorted(src.glob('subtract06-*')):shutil.copyfile(p,scripts/p.name)
shutil.copyfile(src/'host-display-recheck.py',scripts/'host-display-recheck.py')
shutil.copyfile(a.parent/'cleanup-regression-02/post-phy-only.patch',a/'PRIOR_POST_PHY_SUBTRACTION.patch')
shutil.copyfile(a.parent/'cleanup-regression-03/set-a-only.patch',a/'PRIOR_SET_A_SUBTRACTION.patch')
shutil.copyfile(a.parent/'cleanup-regression-04/b1-only.patch',a/'PRIOR_B1_SUBTRACTION.patch')
shutil.copyfile(a.parent/'cleanup-regression-05/provider-probes-only.patch',a/'PRIOR_PROVIDER_SUBTRACTION.patch')
if decision['classification']=='C1_NOT_CAUSAL_AS_A_GROUP':
 working={'classification':decision['classification'],'MSM_SHA256':sha(a/'msm.unstripped.ko'),'package_SHA256':sha(a/'cleanup-c1-06.tar.gz'),'baseline_source_archive_SHA256':'a5b0d624e5d37f493f7099980997f81124b6fe63fef2dfb3deb20f4771bb84e2','recipe':'frozen Probe-12 independent source archive + PRIOR_POST_PHY_SUBTRACTION.patch + PRIOR_SET_A_SUBTRACTION.patch + PRIOR_B1_SUBTRACTION.patch + PRIOR_PROVIDER_SUBTRACTION.patch + c1-only_V2.patch','boot_id':analysis['fresh_boot_id'],'user_observation':decision['user_observation'],'retained_search_half':'C2 sparse VCCA/PLL/PHY/power observations and required shared support'}
 with (a/'NEW_WORKING_SUBTRACTION_BASELINE.json').open('x') as f:json.dump(working,f,indent=2)
manifest={p.relative_to(a).as_posix():sha(p) for p in sorted(a.rglob('*')) if p.is_file()}
with (a/'EVIDENCE_FILE_SHA256SUMS').open('x') as f:f.write(''.join(h+'  '+n+'\n' for n,h in manifest.items()))
bundle=a/'CLEANUP_REGRESSION_06_EVIDENCE.tar.gz'
with tarfile.open(bundle,'x:gz') as t:
 for n in list(manifest)+['EVIDENCE_FILE_SHA256SUMS']:t.add(a/n,arcname='cleanup-regression-06/'+n,recursive=False)
h=sha(bundle)
with (a/'EVIDENCE_SHA256.txt').open('x') as f:f.write(h+'  '+bundle.name+'\n')
with tarfile.open(bundle) as t:
 assert len(t.getmembers())==len(manifest)+1
 for m in t:
  n=m.name.removeprefix('cleanup-regression-06/')
  if n in manifest:assert hashlib.sha256(t.extractfile(m).read()).hexdigest()==manifest[n],n
print('CLASSIFICATION='+decision['classification']+'; EVIDENCE_SHA256='+h+'; BUNDLE_FILES='+str(len(manifest)+1))
