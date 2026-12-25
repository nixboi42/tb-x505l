from pathlib import Path
import hashlib,shutil,tarfile,subprocess,json
root=Path.cwd();run=root/'outputs/native-probe12-stock-phy';deploy=run/'deployment';deploy.mkdir(exist_ok=False)
shutil.copytree(root/'outputs/display-probe-12-stock-phy',deploy/'package')
tools=deploy/'tools';tools.mkdir()
for name in ['common.sh','capture.sh','support.sh','companion.sh','msm-once.sh','preflight.sh','baseline.sh','package-tablet.py','abi.py','logger-confirm.sh','health.sh']:
    dst=tools/('package.py' if name=='package-tablet.py' else name)
    shutil.copy2(root/'session-files'/('probe12-'+name),dst)
    if dst.suffix=='.sh':subprocess.run(['sh','-n',str(dst)],check=True)
entries=[f'{hashlib.sha256(p.read_bytes()).hexdigest()}  tools/{p.name}' for p in sorted(tools.iterdir())]
with (deploy/'TOOLS.sha256').open('x') as f:f.write('\n'.join(entries)+'\n')
archive=run/'probe12-deployment.tar.gz';assert not archive.exists()
def norm(info):
    info.uid=info.gid=0;info.uname=info.gname='root';info.mode=0o755 if info.isdir() or info.name.startswith('tools/') else 0o644;return info
with tarfile.open(archive,'w:gz') as tf:
    for p in sorted(deploy.iterdir()):tf.add(p,arcname=p.name,filter=norm)
with tarfile.open(archive) as tf:
    files=set()
    for m in tf.getmembers():
        assert not m.name.startswith('/') and '..' not in Path(m.name).parts
        assert m.isdir() or m.isfile()
        assert m.mode==(0o755 if m.isdir() or m.name.startswith('tools/') else 0o644)
        if m.isfile():
            files.add(m.name);assert tf.extractfile(m).read()==(deploy/m.name).read_bytes()
    assert files=={p.relative_to(deploy).as_posix() for p in deploy.rglob('*') if p.is_file()}
for manifest,prefix in [(deploy/'package/SHA256SUMS',deploy/'package'),(deploy/'TOOLS.sha256',deploy)]:
    for line in manifest.read_text().splitlines():
        digest,name=line.split('  ',1);assert hashlib.sha256((prefix/name).read_bytes()).hexdigest()==digest
identity={'deployment_sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'files':len(files),'validation':'PASS'}
with (run/'DEPLOYMENT_IDENTITY.json').open('x') as f:json.dump(identity,f,indent=2)
print(json.dumps(identity,indent=2));print('DEPLOYMENT_PATHS_MODES_BYTES_AND_SHELL_SYNTAX_PASS')
