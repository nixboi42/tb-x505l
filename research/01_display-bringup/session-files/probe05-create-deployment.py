from pathlib import Path
import hashlib
import shutil
import tarfile

root = Path.cwd()
run = root/'outputs/native-stage-b-04'
run.mkdir(exist_ok=False)
deploy = run/'deployment'
deploy.mkdir()
shutil.copytree(root/'outputs/display-probe-05', deploy/'package')
tools = deploy/'tools'
tools.mkdir()
mapping = {'package-tablet.py':'package.py'}
for name in ['common.sh','capture.sh','support.sh','companion.sh','msm-once.sh','preflight.sh','baseline.sh','package-tablet.py','abi.py']:
    shutil.copy2(root/'session-files'/('probe05-'+name), tools/mapping.get(name,name))
entries=[]
for p in sorted(tools.iterdir()):
    entries.append(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(deploy).as_posix()}')
with (deploy/'TOOLS.sha256').open('w', newline='\n') as handle:
    handle.write('\n'.join(entries)+'\n')
archive=run/'probe05-deployment.tar.gz'
def norm(info):
    info.uid=info.gid=0; info.uname=info.gname='root'
    info.mode=0o755 if info.isdir() or info.name.startswith('tools/') else 0o644
    return info
with tarfile.open(archive,'w:gz') as tf:
    for p in sorted(deploy.iterdir()): tf.add(p,arcname=p.name,filter=norm)
print('DEPLOYMENT_SHA256='+hashlib.sha256(archive.read_bytes()).hexdigest())
