from pathlib import Path
import hashlib,json,tarfile,shutil
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-02'
preserved=(a/'post-probe-final-preserved.txt').read_text(encoding='utf-8')
dmesg=preserved.split('\nDMESG_BEGIN\n',1)[1].split('\nDMESG_END',1)[0]
with (a/'DMESG_FINAL.txt').open('x',encoding='utf-8') as f:f.write(dmesg+'\n')
trace=[l for l in dmesg.splitlines() if 'TBX505X_TRACE:' in l]
with (a/'DMESG_TRACE_FINAL.txt').open('x',encoding='utf-8') as f:f.write('\n'.join(trace)+'\n')
for n in ['post-probe-state.tar.gz','post-probe-final-state.tar.gz']:
 with tarfile.open(a/n) as t:
  assert t.getmembers()
  for m in t:
   if m.isfile():t.extractfile(m).read()
src=Path.cwd()/'session-files'
scripts=a/'host-scripts';scripts.mkdir()
for p in sorted(src.glob('subtract02-*')):shutil.copyfile(p,scripts/p.name)
shutil.copyfile(src/'host-display-recheck.py',scripts/'host-display-recheck.py')
manifest={p.relative_to(a).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(a.rglob('*')) if p.is_file()}
with (a/'EVIDENCE_FILE_SHA256SUMS').open('x') as f:f.write(''.join(h+'  '+n+'\n' for n,h in manifest.items()))
bundle=a/'CLEANUP_REGRESSION_02_EVIDENCE.tar.gz'
with tarfile.open(bundle,'x:gz') as t:
 for n in list(manifest)+['EVIDENCE_FILE_SHA256SUMS']:t.add(a/n,arcname='cleanup-regression-02/'+n,recursive=False)
h=hashlib.sha256(bundle.read_bytes()).hexdigest()
with (a/'EVIDENCE_SHA256.txt').open('x') as f:f.write(h+'  '+bundle.name+'\n')
with tarfile.open(bundle) as t:
 assert len(t.getmembers())==len(manifest)+1
 for m in t:
  n=m.name.removeprefix('cleanup-regression-02/')
  if n in manifest:assert hashlib.sha256(t.extractfile(m).read()).hexdigest()==manifest[n],n
print('CLASSIFICATION=POST_PHY_GROUP_NOT_CAUSAL')
print('EVIDENCE_SHA256='+h)
print('BUNDLE_FILES='+str(len(manifest)+1)+'; final dmesg trace lines='+str(len(trace)))
