"""One-shot offline evidence bundler; no tablet/build/source mutation."""
from pathlib import Path,PurePosixPath
import hashlib,json,tarfile,re,subprocess
root=Path.cwd();run=root/'outputs/native-stage-b-09';build=root/'outputs/dsi-video-build-10'
archive=root/'outputs/native-stage-b-09-evidence.tar.gz';receipt=run/'FINAL_ARCHIVE_VERIFICATION.json'
inventory=run/'EVIDENCE_SHA256SUMS';sidecar=Path(str(archive)+'.sha256')
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
def streamsha(f):
 h=hashlib.sha256()
 for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
for p in [archive,receipt,inventory,sidecar,run/'SOURCE_PARENT_VERIFICATION.json']:assert not p.exists(),p
for n in ['LOGGER_CLOSURE.md','SCREEN_OBSERVATION.md','NATIVE_STAGE_B_09_RESULT.md','metrics-final.json','HS_WINDOW_METRICS.json']:assert (run/n).is_file(),n
assert 'closed' in (run/'LOGGER_CLOSURE.md').read_text().lower()
parents=json.loads((root/'outputs/native-stage-b-08/PARENT_AND_FINAL_SOURCE_VERIFICATION.json').read_text())['parent_artifacts']
parents.update({'outputs/display-probe-09/payload/modules/msm.ko':'ab0dc96aee2c9b9c722a0fec1d24d03d0e9112a64577d0996b9a8121816a8b29','outputs/display-probe-09.tar.gz':'e0180c0392c2f72cc903759ea2a9e61eb7333ee2ecb11a7404f2078cf2302c2f','outputs/native-stage-b-08-evidence.tar.gz':'1db7c3d704a83fe9694c733b84a7539bbaa0ab2f834803a8cbcfb64b122e88cd'})
for p,h in parents.items():assert sha(root/p)==h,p
base=Path('/home/user/tbx505x/session-2026-09-27');source=base/'dsi-video-build-10/source';parent=base/'dsi-video-build-09/source'
config=base/'dsi-video-build-10/build/.config'
assert sha(config)==sha(base/'dsi-video-build-09/build/.config')=='64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803'
assert hashlib.sha256(subprocess.check_output(['git','diff','--binary'],cwd=parent)).hexdigest()=='f896f39b9762d91913e1b52a3dd5dc7f3f0f105e8c18eb16353651fd92261d7b'
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=source).decode().strip()=='57ea9b913b941efb86215f9997e13c8ad7172986'
assert hashlib.sha256(subprocess.check_output(['git','diff','--binary'],cwd=source)).hexdigest()==sha(build/'full-tracked.patch')
checked={}
for line in (build/'instrumented-source.sha256').read_text().splitlines():
 h,p=line.split('  ',1);assert sha(source/p)==h
 assert sha(build/'source-files'/p.removeprefix('drivers/gpu/drm/msm/'))==h;checked[p]=h
assert sha(build/'probe10-only.patch')=='88f4df60fa099906f7f1d3373c55fb51017a557412ebb170d3f84716a1c8f188'
identity=json.loads((build/'package-identities.json').read_text());pkg=root/'outputs/display-probe-10'
assert sha(pkg/'payload/modules/msm.ko')==identity['MSM_SHA256']==sha(base/'dsi-video-build-10/objects-probe10/msm.ko')
assert sha(root/'outputs/display-probe-10.tar.gz')==identity['PACKAGE_SHA256']
assert sha(pkg/'SHA256SUMS')==identity['MANIFEST_SHA256']
for manifest,dirpath in [(pkg/'SHA256SUMS',pkg),(run/'deployment/TOOLS.sha256',run/'deployment')]:
 for line in manifest.read_text().splitlines():
  h,p=line.split('  ',1);assert sha(dirpath/p)==h
assert len([p for p in pkg.rglob('*') if p.is_file()])==17
for p in (pkg/'payload').rglob('*'):
 if p.is_file() and p.name!='msm.ko':assert p.read_bytes()==(root/'outputs/display-probe-09'/p.relative_to(pkg)).read_bytes()
text=(run/'msm-once.txt').read_text()
starts=re.findall(r'^.*START ONE exact-path insmod .*msm\.ko.*$',text,re.M)
ends=re.findall(r'^.*END ONE exact-path insmod msm rc=([0-9]+).*$',text,re.M)
assert len(starts)==len(ends)==1
with (run/'SOURCE_PARENT_VERIFICATION.json').open('x') as f:json.dump({'parents':parents,'source_files':checked,'identities':identity,'attempts':1,'msm_rc':ends[0],'source_identity':'RELATED_SOURCE','verdict':'PASS'},f,indent=2);f.write('\n')
entries=[]
for dirpath,prefix in [(run,'native-stage-b-09'),(build,'dsi-video-build-10'),(root/'outputs/probe10-analysis','probe10-analysis')]:
 for p in sorted(dirpath.rglob('*')):
  assert not p.is_symlink(),p
  if not p.is_file() or p in [receipt,inventory]:continue
  if dirpath==run and p.relative_to(run).parts[0]=='deployment':continue
  entries.append((p,prefix+'/'+p.relative_to(dirpath).as_posix()))
entries.append((root/'outputs/display-probe-10.tar.gz','display-probe-10.tar.gz'))
for p in sorted((root/'session-files').glob('probe10-*')):
 if p.is_file():entries.append((p,'session-files/'+p.name))
entries += [(root/'session-files/host-probe03.py','session-files/host-probe03.py'),(root/'session-files/host-probe10.py','session-files/host-probe10.py'),(config,'dsi-video-build-10/build-config.config'),(base/'dsi-video-build-10/build/Module.symvers','dsi-video-build-10/Module.symvers')]
assert len(set(n for p,n in entries))==len(entries)
for p,n in entries:
 assert not p.is_symlink();assert not PurePosixPath(n).is_absolute() and '..' not in PurePosixPath(n).parts
digests={n:sha(p) for p,n in entries}
with inventory.open('x') as f:f.write(''.join(digests[n]+'  '+n+'\n' for p,n in entries))
entries.append((inventory,'EVIDENCE_SHA256SUMS'));digests['EVIDENCE_SHA256SUMS']=sha(inventory)
def norm(i):i.uid=i.gid=0;i.uname=i.gname='root';i.mode=0o644;return i
with archive.open('xb') as f:
 with tarfile.open(fileobj=f,mode='w:gz') as tf:
  for p,n in entries:assert sha(p)==digests[n];tf.add(p,arcname=n,recursive=False,filter=norm)
with tarfile.open(archive) as tf:
 members=tf.getmembers();assert len(members)==len(digests)
 assert {m.name for m in members}==set(digests)
 for m in members:
  assert m.isfile() and not m.issym() and not m.islnk()
  with tf.extractfile(m) as f:assert streamsha(f)==digests[m.name],m.name
for p,n in entries:assert sha(p)==digests[n]
h=sha(archive)
with sidecar.open('x') as f:f.write(h+'  '+archive.name+'\n')
result={'evidence_sha256':h,'files':len(entries),'all_embedded_checksums':'PASS','inputs_unchanged':'PASS','parents_unchanged':'PASS','source_unchanged_after_build':'PASS','msm_attempts':1,'msm_rc':ends[0],'identities':identity,'verdict':'EVIDENCE_ARCHIVE_VERIFY_PASS'}
with receipt.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps(result,indent=2))
