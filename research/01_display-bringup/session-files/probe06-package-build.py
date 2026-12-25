from pathlib import Path
import hashlib, shutil, tarfile

root = Path.cwd()
build = root/'outputs/scanout-build-06'
old = root/'outputs/display-probe-05'
pkg = root/'outputs/display-probe-06'
pkg.mkdir(exist_ok=False)
for name, digest in [('payload/dtb/sdm429-lenovo-tbx505x.dtb', '4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d'), ('payload/modules/ubwc_config.ko', '397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953'), ('payload/modules/panel-inx-ili9881c-800p.ko', '785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6')]:
    assert hashlib.sha256((old/name).read_bytes()).hexdigest() == digest
    (pkg/name).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(old/name, pkg/name)
module = Path('/home/user/tbx505x/session-2026-09-27/scanout-build-06/objects-probe06/msm.ko')
assert hashlib.sha256(module.read_bytes()).hexdigest() == '6d151001f3726d4e80ca1d5a291b0a7cc2e5c77bd3104d567b001d258843c853'
shutil.copy2(module, pkg/'payload/modules/msm.ko')
for name in ['README.md', 'ABI_REPORT.md', 'BUILD_PROVENANCE.md', 'STATIC_SAFETY_REVIEW.md', 'INSTRUMENTATION.md', 'probe06-only.patch']:
    shutil.copy2(build/name, pkg/name)
payload = ['sha256\tbytes\tmode\tpath']
for p in sorted((pkg/'payload').rglob('*')):
    if p.is_file(): payload.append(f'{hashlib.sha256(p.read_bytes()).hexdigest()}\t{p.stat().st_size}\t0644\t{p.relative_to(pkg).as_posix()}')
with (pkg/'PAYLOAD_MANIFEST.tsv').open('x', newline='\n') as f: f.write('\n'.join(payload)+'\n')
entries = [f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(pkg).as_posix()}' for p in sorted(pkg.rglob('*')) if p.is_file()]
assert len(entries) == 11
with (pkg/'SHA256SUMS').open('x', newline='\n') as f: f.write('\n'.join(entries)+'\n')
archive = root/'outputs/display-probe-06.tar.gz'
assert not archive.exists()
def norm(info):
    info.uid=info.gid=0; info.uname=info.gname='root'; info.mode=0o755 if info.isdir() else 0o644
    return info
with tarfile.open(archive, 'w:gz') as tf: tf.add(pkg, arcname='display-probe-06', filter=norm)
print('MSM_SHA256='+hashlib.sha256(module.read_bytes()).hexdigest())
print('PACKAGE_ARCHIVE_SHA256='+hashlib.sha256(archive.read_bytes()).hexdigest())
print('MANIFEST_SHA256='+hashlib.sha256((pkg/'SHA256SUMS').read_bytes()).hexdigest())
print('PACKAGE_FILES=12; MANIFEST_ENTRIES=11; PAYLOAD_FILES=4')
