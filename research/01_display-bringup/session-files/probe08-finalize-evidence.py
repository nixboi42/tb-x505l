"""Bundle closed, local Probe-08 evidence only. No tablet access or build."""
from pathlib import Path
import hashlib,json,subprocess,tarfile
root=Path.cwd();run=root/'outputs/native-stage-b-07';build=root/'outputs/dsi-video-build-08'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
parents={
 'outputs/display-probe-07/payload/modules/msm.ko':'d0e8a53e4c7523b8f4c69ebe798c521ab78657efd2ca70c2912d3658eae2a5cd',
 'outputs/display-probe-07.tar.gz':'7ba23c76da712496b03c538b63cdf3e99f44293082725394ecceb82ac91bedd6',
 'outputs/native-stage-b-06-evidence.tar.gz':'ddd1859b726a73e38520f57aa9ea0f5368a1a8fabaabd1f913c3b59bfe171c23',
 'outputs/display-probe-06/payload/modules/msm.ko':'6d151001f3726d4e80ca1d5a291b0a7cc2e5c77bd3104d567b001d258843c853',
 'outputs/native-stage-b-05-evidence-reviewed.tar.gz':'bef45499491cbf735e64a4544b0665924c85d0f583acf28e89182d4e814de669',
 'outputs/native-stage-b-04-evidence.tar.gz':'12ae6d22008847239f3a65294af0d2ec3634529be52ce29004f92237255fd9fc',
 'outputs/native-stage-b-03-evidence.tar.gz':'3374baed7f19b23d7c1d2f5af66ecce700cdea36e5f06df4c0945247c1c7e8e3'}
for name,expected in parents.items():assert sha(root/name)==expected,name
base=Path('/home/user/tbx505x/session-2026-09-27');branch=base/'dsi-video-build-08'
source=branch/'source';config=branch/'build/.config';parent=base/'dsi-video-build-07'
assert sha(config)==sha(parent/'build/.config')=='64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803'
assert sha(parent/'objects-probe07/msm.ko')==parents['outputs/display-probe-07/payload/modules/msm.ko']
parentpatch=subprocess.check_output(['git','diff','--binary'],cwd=parent/'source')
assert hashlib.sha256(parentpatch).hexdigest()=='0a9de03c10af172f43f7a73dbb3fa132032214404fbd35dbae086a7a1d45ad3c'
checked=[]
for line in (build/'instrumented-source.sha256').read_text().splitlines():
 digest,name=line.split('  ',1);assert sha(source/name)==digest,name;checked.append(name)
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=source).decode().strip()=='57ea9b913b941efb86215f9997e13c8ad7172986'
with (run/'PARENT_AND_FINAL_SOURCE_VERIFICATION.json').open('x',newline='\n') as f:
 json.dump({'parent_artifacts':parents,'probe07_source_patch_sha256':hashlib.sha256(parentpatch).hexdigest(),'probe08_source_files_verified':checked,'config_sha256':sha(config),'source_identity':'RELATED_SOURCE','verdict':'PASS'},f,indent=2)
metrics=json.loads((run/'metrics-final.json').read_text());assert metrics['result']['NEXT_DECISION']=='MORE_INSTRUMENTATION_REQUIRED'
assert metrics['probe08_trace_lines']==158 and metrics['probe08_lines_missing_dmesg']==0
assert metrics['video_buffer_end']['dropped']=='1' and metrics['overflow_onset_width_us']==22.866
assert len((run/'DECISIVE_TRACE_LINES-final.txt').read_text().splitlines())==23
assert all(v=='0' for v in metrics['module_rcs'].values())
assert sha(root/'outputs/display-probe-08.tar.gz')=='47cc9c8cf811f68a5649f8d69d5dde1ca3a313304acbaa3f1122a142cb57d1bb'
entries=[]
for p in sorted(run.rglob('*')):
 if not p.is_file():continue
 relative=p.relative_to(run)
 if relative.parts[0]=='deployment' or p.name=='probe08-deployment.tar.gz' or p.name.startswith('EVIDENCE_SHA256SUMS'):continue
 entries.append((p,'native-stage-b-07/'+relative.as_posix()))
for p in sorted(build.rglob('*')):
 if p.is_file():entries.append((p,'dsi-video-build-08/'+p.relative_to(build).as_posix()))
entries.extend([(root/'outputs/display-probe-08.tar.gz','display-probe-08.tar.gz'),(run/'probe08-deployment.tar.gz','probe08-deployment.tar.gz')])
for p in sorted((run/'deployment/tools').iterdir()):entries.append((p,'deployment-tools/'+p.name))
entries.append((run/'deployment/TOOLS.sha256','deployment-tools/TOOLS.sha256'))
for p in sorted((root/'session-files').glob('probe08-*')):
 if p.is_file():entries.append((p,'session-files/'+p.name))
entries.append((root/'session-files/host-probe03.py','session-files/host-probe03.py'))
entries.append((config,'dsi-video-build-08/build-config.config'))
symvers=branch/'build/Module.symvers'
if symvers.is_file():entries.append((symvers,'dsi-video-build-08/Module.symvers'))
assert len({name for _,name in entries})==len(entries)
digests={name:sha(p) for p,name in entries};inventory=run/'EVIDENCE_SHA256SUMS'
with inventory.open('x',newline='\n') as f:f.write('\n'.join(digests[name]+'  '+name for _,name in entries)+'\n')
entries.append((inventory,'EVIDENCE_SHA256SUMS'));digests['EVIDENCE_SHA256SUMS']=sha(inventory)
archive=root/'outputs/native-stage-b-07-evidence.tar.gz';assert not archive.exists()
def norm(info):
 info.uid=info.gid=0;info.uname=info.gname='root';info.mode=0o644;return info
with tarfile.open(archive,'w:gz') as tf:
 for p,name in entries:tf.add(p,arcname=name,recursive=False,filter=norm)
digest=sha(archive)
with Path(str(archive)+'.sha256').open('x',newline='\n') as f:f.write(digest+'  '+archive.name+'\n')
with tarfile.open(archive) as tf:
 actual={m.name:m for m in tf.getmembers()};assert set(actual)==set(digests)
 for name,expected in digests.items():assert hashlib.sha256(tf.extractfile(actual[name]).read()).hexdigest()==expected,name
receipt={'evidence_sha256':digest,'evidence_files':len(entries),'all_embedded_checksums':'PASS','parent_artifacts_unchanged':'PASS','probe08_source_unchanged_after_build':'PASS','verdict':'EVIDENCE_ARCHIVE_VERIFY_PASS'}
with (run/'FINAL_ARCHIVE_VERIFICATION.json').open('x',newline='\n') as f:json.dump(receipt,f,indent=2)
print(json.dumps(receipt,indent=2))
