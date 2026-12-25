from pathlib import Path, PurePosixPath
import hashlib, tarfile, subprocess
root=Path.cwd(); deploy=root/'outputs/native-stage-b-05/deployment'
with tarfile.open(root/'outputs/native-stage-b-05/probe06-deployment.tar.gz') as tf:
    files={}
    for m in tf.getmembers():
        assert not PurePosixPath(m.name).is_absolute() and '..' not in PurePosixPath(m.name).parts
        assert m.isdir() or m.isfile()
        assert m.mode == (0o755 if m.isdir() or m.name.startswith('tools/') else 0o644), m.name
        if m.isfile(): files[m.name]=tf.extractfile(m).read()
    actual={p.relative_to(deploy).as_posix() for p in deploy.rglob('*') if p.is_file()}
    assert set(files)==actual
    for name,data in files.items():assert data==(deploy/name).read_bytes(), name
for p in (deploy/'tools').glob('*.sh'):
    subprocess.run(['sh','-n',str(p)],check=True)
for manifest in ['package/SHA256SUMS','TOOLS.sha256']:
    prefix=deploy/'package' if manifest.startswith('package/') else deploy
    for line in (deploy/manifest).read_text().splitlines():
        digest,name=line.split('  ',1)
        assert hashlib.sha256((prefix/name).read_bytes()).hexdigest()==digest, name
print('DEPLOYMENT_ARCHIVE_PATHS_MODES_BYTES_PASS; TOOLS_SHELL_SYNTAX_PASS; ALL_CHECKSUMS_PASS')
