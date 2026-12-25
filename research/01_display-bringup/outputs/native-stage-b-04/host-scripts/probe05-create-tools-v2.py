from pathlib import Path
import hashlib
import tarfile
root=Path.cwd()
deploy=root/'outputs/native-stage-b-04/deployment-tools-v2'
deploy.mkdir(exist_ok=False)
tools=deploy/'tools'; tools.mkdir()
for p in (root/'outputs/native-stage-b-04/deployment/tools').iterdir():
    text=p.read_text().replace('probe-05-native-04','probe-05-native-04-v2')
    with (tools/p.name).open('w', encoding='utf-8', newline='\n') as handle: handle.write(text)
entries=[f'{hashlib.sha256(p.read_bytes()).hexdigest()}  tools/{p.name}' for p in sorted(tools.iterdir())]
with (deploy/'TOOLS.sha256').open('w',newline='\n') as handle: handle.write('\n'.join(entries)+'\n')
archive=root/'outputs/native-stage-b-04/probe05-tools-v2.tar.gz'
def norm(info):
    info.uid=info.gid=0; info.uname=info.gname='root'
    info.mode=0o755 if info.isdir() or info.name.startswith('tools/') else 0o644
    return info
with tarfile.open(archive,'w:gz') as tf:
    for p in sorted(deploy.iterdir()): tf.add(p,arcname=p.name,filter=norm)
print('TOOLS_V2_SHA256='+hashlib.sha256(archive.read_bytes()).hexdigest())
print('PACKAGE_MANIFEST_SHA256='+hashlib.sha256((root/'outputs/display-probe-05/SHA256SUMS').read_bytes()).hexdigest())
