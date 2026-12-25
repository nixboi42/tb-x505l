"""Bundle only local Probe-07 evidence. No tablet connection or build."""
from pathlib import Path
import hashlib, json, subprocess, tarfile

root=Path.cwd(); run=root/'outputs/native-stage-b-06'; build=root/'outputs/dsi-video-build-07'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
parents={
 'outputs/display-probe-06/payload/modules/msm.ko':'6d151001f3726d4e80ca1d5a291b0a7cc2e5c77bd3104d567b001d258843c853',
 'outputs/native-stage-b-05-evidence-reviewed.tar.gz':'bef45499491cbf735e64a4544b0665924c85d0f583acf28e89182d4e814de669',
 'outputs/native-stage-b-04-evidence.tar.gz':'12ae6d22008847239f3a65294af0d2ec3634529be52ce29004f92237255fd9fc',
 'outputs/native-stage-b-03-evidence.tar.gz':'3374baed7f19b23d7c1d2f5af66ecce700cdea36e5f06df4c0945247c1c7e8e3',
}
for name,expected in parents.items():assert sha(root/name)==expected,name
base=Path('/home/user/tbx505x/session-2026-09-27')
source=base/'dsi-video-build-07/source'; config=base/'dsi-video-build-07/build/.config'
assert sha(config)=='64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803'
assert sha(base/'scanout-build-06/objects-probe06/msm.ko')==parents['outputs/display-probe-06/payload/modules/msm.ko']
assert sha(base/'scanout-build-06/build/.config')==sha(config)
parent_patch=subprocess.check_output(['git','diff','--binary'],cwd=base/'scanout-build-06/source')
assert hashlib.sha256(parent_patch).hexdigest()=='a1b15a5e99907b3ea4f09e83742513f003bc09c7ca1ad75c48a9fa7492ef0474'
for line in (build/'instrumented-source.sha256').read_text().splitlines():
    digest,name=line.split('  ',1); assert sha(source/name)==digest,name
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=source).decode().strip()=='57ea9b913b941efb86215f9997e13c8ad7172986'
with (run/'PARENT_AND_FINAL_SOURCE_VERIFICATION.json').open('x',newline='\n') as f:
    json.dump({'parent_artifacts':parents,'probe06_source_patch_sha256':hashlib.sha256(parent_patch).hexdigest(),'probe07_instrumented_source_manifest':'ALL_6_MATCH','config_sha256':sha(config),'source_identity':'RELATED_SOURCE','verdict':'PASS'},f,indent=2)
metrics=json.loads((run/'metrics-final.json').read_text())
assert metrics['ordering']=='FIFO_OVERFLOW_FIRST' and metrics['video_buffer_end']['dropped']=='0'
assert metrics['probe07_trace_lines']==193 and len((run/'DECISIVE_TRACE_LINES-final.txt').read_text().splitlines())==23
assert all(v=='0' for v in metrics['module_rcs'].values())
entries=[]
for p in sorted(run.rglob('*')):
    if not p.is_file():continue
    relative=p.relative_to(run)
    if relative.parts[0]=='deployment' or p.name=='probe07-deployment.tar.gz' or p.name.startswith('EVIDENCE_SHA256SUMS'):continue
    entries.append((p,'native-stage-b-06/'+relative.as_posix()))
for p in sorted(build.rglob('*')):
    if p.is_file():entries.append((p,'dsi-video-build-07/'+p.relative_to(build).as_posix()))
entries.append((root/'outputs/display-probe-07.tar.gz','display-probe-07.tar.gz'))
entries.append((run/'probe07-deployment.tar.gz','probe07-deployment.tar.gz'))
for p in sorted((run/'deployment/tools').iterdir()):entries.append((p,'deployment-tools/'+p.name))
entries.append((run/'deployment/TOOLS.sha256','deployment-tools/TOOLS.sha256'))
for p in sorted((root/'session-files').glob('probe07-*')):
    if p.is_file():entries.append((p,'session-files/'+p.name))
entries.append((root/'session-files/host-probe03.py','session-files/host-probe03.py'))
entries.append((config,'dsi-video-build-07/build-config.config'))
symvers=base/'dsi-video-build-07/build/Module.symvers'
if symvers.is_file():entries.append((symvers,'dsi-video-build-07/Module.symvers'))
assert len({name for _,name in entries})==len(entries)
digests={name:sha(p) for p,name in entries}
inventory=run/'EVIDENCE_SHA256SUMS';assert not inventory.exists()
with inventory.open('x',newline='\n') as f:f.write('\n'.join(digests[name]+'  '+name for _,name in entries)+'\n')
entries.append((inventory,'EVIDENCE_SHA256SUMS'));digests['EVIDENCE_SHA256SUMS']=sha(inventory)
archive=root/'outputs/native-stage-b-06-evidence.tar.gz';assert not archive.exists()
def norm(info):
    info.uid=info.gid=0;info.uname=info.gname='root';info.mode=0o644
    return info
with tarfile.open(archive,'w:gz') as tf:
    for p,name in entries:tf.add(p,arcname=name,recursive=False,filter=norm)
digest=sha(archive)
with Path(str(archive)+'.sha256').open('x',newline='\n') as f:f.write(digest+'  '+archive.name+'\n')
with tarfile.open(archive) as tf:
    actual={m.name:m for m in tf.getmembers()}
    assert set(actual)==set(digests)
    for name,expected in digests.items():assert hashlib.sha256(tf.extractfile(actual[name]).read()).hexdigest()==expected,name
receipt={'evidence_sha256':digest,'evidence_files':len(entries),'all_embedded_checksums':'PASS','parent_artifacts_unchanged':'PASS','probe07_source_unchanged_after_build':'PASS','verdict':'EVIDENCE_ARCHIVE_VERIFY_PASS'}
with (run/'FINAL_ARCHIVE_VERIFICATION.json').open('x',newline='\n') as f:json.dump(receipt,f,indent=2)
print(json.dumps(receipt,indent=2))
