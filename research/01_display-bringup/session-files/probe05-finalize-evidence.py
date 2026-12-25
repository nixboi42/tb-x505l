from pathlib import Path
from hashlib import sha256
import shutil
import tarfile
import json

root=Path.cwd()
run=root/'outputs/native-stage-b-04'
archive=root/'outputs/native-stage-b-04-evidence.tar.gz'
hashfile=root/'outputs/native-stage-b-04-evidence.tar.gz.sha256'
assert not archive.exists() and not hashfile.exists()
def digest(p):
    h=sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''): h.update(block)
    return h.hexdigest()
assert digest(root/'outputs/display-probe-05.tar.gz')=='76a71539de15679a5fc42c871e45f02a62841d4939420c5f25e9bac475caeb19'
shutil.copy2(root/'outputs/display-probe-05.tar.gz',run/'display-probe-05.tar.gz')
shutil.copytree(root/'outputs/clock-fix-build-05',run/'build-provenance')
scripts=run/'host-scripts';scripts.mkdir()
for p in (root/'session-files').glob('*probe05*'):
    shutil.copy2(p,scripts/p.name)
shutil.copy2(root/'session-files/host-probe03.py',scripts/'host-probe03.py')
summary=json.loads((run/'analysis.json').read_text())
assert summary['causal_classification']=='CLOCK_CAUSAL_CONFIRMED'
assert summary['packet_results']==211 and summary['trace_lines']==778
assert len((run/'trace-most-informative.txt').read_text().splitlines())==24
entries=[]
for p in sorted(run.rglob('*')):
    if p.is_file() and p.name!='EVIDENCE_SHA256SUMS': entries.append(f'{digest(p)}  {p.relative_to(run).as_posix()}')
with (run/'EVIDENCE_SHA256SUMS').open('w',newline='\n') as f: f.write('\n'.join(entries)+'\n')
with tarfile.open(archive,'w:gz',compresslevel=9) as tf: tf.add(run,arcname=run.name)
with tarfile.open(archive,'r:gz') as tf:
    count=len(tf.getmembers())
    assert tf.getmember(run.name+'/kernel-live.log').size== (run/'kernel-live.log').stat().st_size
with hashfile.open('w',newline='\n') as f:f.write(f'{digest(archive)}  {archive.name}\n')
for line in entries:
    h,path=line.split('  ',1); assert digest(run/path)==h
print(f'EVIDENCE_FILES={len(entries)} ARCHIVE_MEMBERS={count} MANIFEST_MISMATCHES=0')
print('EVIDENCE_SHA256='+digest(archive))
