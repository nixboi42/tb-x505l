from pathlib import Path
import hashlib,json,tarfile,shutil
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-08'
scripts=a/'analysis-scripts';scripts.mkdir()
for p in Path('session-files').glob('residual08-*'):shutil.copyfile(p,scripts/p.name)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
identities={
 'working_MSM':(a.parent/'cleanup-regression-07/msm.unstripped.ko','7f991c4092d7283920bf48e71b21e74501178d887b06b6a55b2a7963e6e8eb73'),
 'clean_MSM':(a.parent/'build/msm.ko','03e6215e182195bf99d67ed5c34471b08796f45c1a9423e875bb058d09c8473a'),
 'working_package':(a.parent/'cleanup-regression-07/cleanup-c2-07.tar.gz','1a1acc2bac9ebe6a24393def85939cf864d043ec5a7e9ed443fe61b353e9c5e4'),
 'working_evidence':(a.parent/'cleanup-regression-07/CLEANUP_REGRESSION_07_EVIDENCE.tar.gz','fc22543c950f69f0349bad3331c022580d345faf633cd2bc7c335fd4eb5a1afe')}
for p,h in identities.values():assert sha(p)==h,p
with (a/'INPUT_IDENTITY.json').open('x') as f:json.dump({n:{'path':str(p),'SHA256':h} for n,(p,h) in identities.items()},f,indent=2)
files={p.relative_to(a).as_posix():sha(p) for p in sorted(a.rglob('*')) if p.is_file()}
with (a/'STATIC_FILE_SHA256SUMS').open('x') as f:f.write(''.join(h+'  '+n+'\n' for n,h in files.items()))
bundle=a/'CLEANUP_REGRESSION_08_STATIC_EVIDENCE.tar.gz'
with tarfile.open(bundle,'x:gz') as t:
 for n in [*files,'STATIC_FILE_SHA256SUMS']:t.add(a/n,arcname='cleanup-regression-08/'+n,recursive=False)
with tarfile.open(bundle) as t:
 for m in t:
  n=m.name.removeprefix('cleanup-regression-08/')
  if n in files:assert hashlib.sha256(t.extractfile(m).read()).hexdigest()==files[n],n
h=sha(bundle)
with (a/'STATIC_EVIDENCE_SHA256.txt').open('x') as f:f.write(h+'  '+bundle.name+'\n')
print('Static evidence verified:',h,'files',len(files)+1)
