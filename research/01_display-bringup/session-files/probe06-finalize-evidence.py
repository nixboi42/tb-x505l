from pathlib import Path
import hashlib, tarfile, sys
revision='-reviewed' if sys.argv[1:]==['reviewed'] else ''
root=Path.cwd(); run=root/'outputs/native-stage-b-05'; build=root/'outputs/scanout-build-06'
entries=[]
for p in sorted(run.rglob('*')):
    if not p.is_file():continue
    relative=p.relative_to(run)
    if relative.parts[0]=='deployment' or p.name=='probe06-deployment.tar.gz' or p.name.startswith('EVIDENCE_SHA256SUMS'):continue
    entries.append((p,'native-stage-b-05/'+relative.as_posix()))
for p in sorted(build.rglob('*')):
    if p.is_file():entries.append((p,'scanout-build-06/'+p.relative_to(build).as_posix()))
entries.append((root/'outputs/display-probe-06.tar.gz','display-probe-06.tar.gz'))
for p in sorted((run/'deployment/tools').iterdir()):entries.append((p,'deployment-tools/'+p.name))
entries.append((run/'deployment/TOOLS.sha256','deployment-tools/TOOLS.sha256'))
for p in sorted((root/'session-files').glob('probe06-*')):
    if p.is_file():entries.append((p,'session-files/'+p.name))
inventory=run/('EVIDENCE_SHA256SUMS'+revision)
assert not inventory.exists()
with inventory.open('x',newline='\n') as f:
    f.write('\n'.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {name}' for p,name in entries)+'\n')
entries.append((inventory,'EVIDENCE_SHA256SUMS'))
archive=root/('outputs/native-stage-b-05-evidence'+revision+'.tar.gz')
assert not archive.exists()
def norm(info):
    info.uid=info.gid=0;info.uname=info.gname='root';info.mode=0o644
    return info
with tarfile.open(archive,'w:gz') as tf:
    for p,name in entries:tf.add(p,arcname=name,recursive=False,filter=norm)
digest=hashlib.sha256(archive.read_bytes()).hexdigest()
with Path(str(archive)+'.sha256').open('x',newline='\n') as f:f.write(digest+'  '+archive.name+'\n')
# Re-read archive and verify every embedded file against the inventory.
with tarfile.open(archive) as tf:
    actual={m.name:m for m in tf.getmembers()}
    assert set(actual)=={name for _,name in entries}
    for p,name in entries:
        assert hashlib.sha256(tf.extractfile(actual[name]).read()).hexdigest()==hashlib.sha256(p.read_bytes()).hexdigest(),name
print('EVIDENCE_SHA256='+digest)
print('EVIDENCE_FILES='+str(len(entries)))
print('EVIDENCE_ARCHIVE_VERIFY_PASS')
