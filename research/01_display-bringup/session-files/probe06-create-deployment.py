from pathlib import Path
import hashlib, shutil, tarfile
root = Path.cwd()
run = root/'outputs/native-stage-b-05'
deploy=run/'deployment'; deploy.mkdir(exist_ok=False)
shutil.copytree(root/'outputs/display-probe-06', deploy/'package')
tools=deploy/'tools'; tools.mkdir()
for name in ['common.sh','capture.sh','support.sh','companion.sh','msm-once.sh','preflight.sh','baseline.sh','package-tablet.py','abi.py','logger-confirm.sh','health.sh']:
    shutil.copy2(root/'session-files'/('probe06-'+name), tools/('package.py' if name=='package-tablet.py' else name))
entries=[f'{hashlib.sha256(p.read_bytes()).hexdigest()}  tools/{p.name}' for p in sorted(tools.iterdir())]
with (deploy/'TOOLS.sha256').open('x', newline='\n') as f:f.write('\n'.join(entries)+'\n')
archive=run/'probe06-deployment.tar.gz'; assert not archive.exists()
def norm(info):
    info.uid=info.gid=0;info.uname=info.gname='root'
    info.mode=0o755 if info.isdir() or info.name.startswith('tools/') else 0o644
    return info
with tarfile.open(archive,'w:gz') as tf:
    for p in sorted(deploy.iterdir()):tf.add(p,arcname=p.name,filter=norm)
print('DEPLOYMENT_SHA256='+hashlib.sha256(archive.read_bytes()).hexdigest())
