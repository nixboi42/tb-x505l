"""Build a new checked package from the accepted companions and actual MSM."""
from pathlib import Path
import hashlib,shutil,tarfile,json
root=Path.cwd();build=root/'outputs/dsi-video-build-10';old=root/'outputs/display-probe-09';pkg=root/'outputs/display-probe-10'
pkg.mkdir(exist_ok=False);sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
for name,digest in [('payload/dtb/sdm429-lenovo-tbx505x.dtb','4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d'),('payload/modules/ubwc_config.ko','397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953'),('payload/modules/panel-inx-ili9881c-800p.ko','785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6')]:
 assert sha(old/name)==digest
 (pkg/name).parent.mkdir(parents=True,exist_ok=True);shutil.copy2(old/name,pkg/name)
module=Path('/home/user/tbx505x/session-2026-09-27/dsi-video-build-10/objects-probe10/msm.ko')
assert 'PROBE10_STATIC_ABI_PASS' in (build/'abi-validation.txt').read_text() and sha(module) in (build/'abi-validation.txt').read_text()
shutil.copy2(module,pkg/'payload/modules/msm.ko')
for name in ['README.md','ABI_REPORT.md','BUILD_PROVENANCE.md','STATIC_SAFETY_REVIEW.md','INSTRUMENTATION.md','REGISTER_READ_AUDIT.md','probe10-only.patch','HUNK_AUDIT.md','STATIC_READTHROUGH.md','BURST_BANDWIDTH.md','VIDEO_START_SEQUENCE.md']:shutil.copy2(build/name,pkg/name)
lines=['sha256\tbytes\tmode\tpath']
for p in sorted((pkg/'payload').rglob('*')):
 if p.is_file():lines.append(f'{sha(p)}\t{p.stat().st_size}\t0644\t{p.relative_to(pkg).as_posix()}')
with (pkg/'PAYLOAD_MANIFEST.tsv').open('x') as f:f.write('\n'.join(lines)+'\n')
entries=[f'{sha(p)}  {p.relative_to(pkg).as_posix()}' for p in sorted(pkg.rglob('*')) if p.is_file()];assert len(entries)==16
with (pkg/'SHA256SUMS').open('x') as f:f.write('\n'.join(entries)+'\n')
archive=root/'outputs/display-probe-10.tar.gz';assert not archive.exists()
def norm(info):
 info.uid=info.gid=0;info.uname=info.gname='root';info.mode=0o755 if info.isdir() else 0o644;return info
with tarfile.open(archive,'w:gz') as tf:tf.add(pkg,arcname='display-probe-10',filter=norm)
with tarfile.open(archive) as tf:
 for m in tf.getmembers():
  assert m.isdir() or m.isfile();assert m.mode==(0o755 if m.isdir() else 0o644)
  assert m.name.split('/')[-1] not in ('Image','boot.img')
  if m.isfile():assert tf.extractfile(m).read()==(root/'outputs'/m.name).read_bytes()
identity={'MSM_SHA256':sha(module),'PACKAGE_SHA256':sha(archive),'MANIFEST_SHA256':sha(pkg/'SHA256SUMS'),'PACKAGE_FILES':17,'MANIFEST_ENTRIES':16}
with (build/'package-identities.json').open('x') as f:json.dump(identity,f,indent=2)
print(json.dumps(identity,indent=2));print('PROBE10_PACKAGE_ARCHIVE_PASS')
