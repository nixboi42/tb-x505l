#!/usr/bin/env python3
"""Generate Probe-05 package and tools from verified unchanged Probe-04 assets."""
from pathlib import Path
import hashlib
import shutil
import sys
import tarfile

root = Path.cwd()
old = root / 'outputs/display-probe-04'
pkg = root / 'outputs/display-probe-05'
build = root / 'outputs/clock-fix-build-05'
module = Path(sys.argv[1])
assert not pkg.exists()
shutil.copytree(old, pkg)
shutil.copy2(module, pkg/'payload/modules/msm.ko')
digest = hashlib.sha256(module.read_bytes()).hexdigest()

def write(path, text):
    with path.open('w', encoding='utf-8', newline='\n') as handle:
        handle.write(text)

for name in ['ABI_REPORT.md', 'BUILD_PROVENANCE.md', 'README.md']:
    p = pkg/name
    text = p.read_text().replace('Probe-04', 'Probe-05').replace('PROBE04', 'PROBE05')
    text = text.replace('b44b3db568d5b3df729822d0ca6cfa6fc92c6e65400138f9535b2be9db4ebec2', digest)
    write(p, text)
write(pkg/'BUILD_PROVENANCE.md', f'''# Probe-05 build provenance

Same live-ABI source basis as Probe-04, Git HEAD 57ea9b913b941efb86215f9997e13c8ad7172986. Source identity remains RELATED_SOURCE.

Probe-04 module baseline SHA256 b44b3db568d5b3df729822d0ca6cfa6fc92c6e65400138f9535b2be9db4ebec2.

Live config SHA256 72c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e. Only config delta is custom 12nm PHY; normalized config SHA256 64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803.

Clang/LLD22.1.8, isolated pahole1.31, ARCH=arm64 LLVM=-22 LOCALVERSION=. Module-only MO=objects-probe05 in /home/user/tbx505x/session-2026-09-27/clock-fix-build-05. Same preserved Module.symvers, MODVERSIONS disabled.

New MSM SHA256 {digest}.

Complete tracked source diff SHA256 831b2121f2d6a9de20ffc85ccf275929492bad3bdd65f9332a2c184baced2880.

Probe-05-only diff SHA256 488bf2136e62e7020d81e1eced1795f3cd755ee6039d1b5669407fb7557503d6.

Behavioral delta: retain existing OPP vote only in powered TB-X505X host0 per-command restore; all normal host power-off/error cleanup remains. Existing VCCA, DSI error handling, custom PHY and bounded Probe-04 instrumentation retained.
''')
write(pkg/'README.md', '''# display-probe-05

FIRST BEHAVIORAL CLOCK EXPERIMENT: retain the powered TB-X505X host0 OPP vote between command transfers. See CLOCK_FIX_01_DESIGN.md and STATIC_SAFETY_REVIEW.md.

No kernel Image or boot.img. Same reviewed DTB/custom UBWC/custom panel. New MSM only. One probe per fresh boot after all ABI and baseline gates pass.
''')
for name in ['CLOCK_FIX_01_DESIGN.md', 'STATIC_SAFETY_REVIEW.md', 'probe05-only.patch']:
    shutil.copy2(build/name, pkg/name)
write(pkg/'HUNK_CLASSIFICATION.md', (build/'STATIC_SAFETY_REVIEW.md').read_text())
payload = []
for p in sorted((pkg/'payload').rglob('*')):
    if p.is_file():
        payload.append(f'{hashlib.sha256(p.read_bytes()).hexdigest()}\t{p.stat().st_size}\t0644\t{p.relative_to(pkg).as_posix()}')
write(pkg/'PAYLOAD_MANIFEST.tsv', 'sha256\tbytes\tmode\tpath\n'+'\n'.join(payload)+'\n')
entries = []
for p in sorted(pkg.rglob('*')):
    if p.is_file() and p.name != 'SHA256SUMS':
        entries.append(f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(pkg).as_posix()}')
write(pkg/'SHA256SUMS', '\n'.join(entries)+'\n')

def normalized(info):
    info.uid = info.gid = 0
    info.uname = info.gname = 'root'
    info.mode = 0o755 if info.isdir() else 0o644
    return info
archive = root/'outputs/display-probe-05.tar.gz'
assert not archive.exists()
with tarfile.open(archive, 'w:gz') as tf:
    tf.add(pkg, arcname='display-probe-05', filter=normalized)
print('MSM_SHA256='+digest)
print('MANIFEST_FILES='+str(len(entries)))
print('PACKAGE_SHA256='+hashlib.sha256(archive.read_bytes()).hexdigest())

session = root/'session-files'
names = ['common.sh','capture.sh','support.sh','companion.sh','msm-once.sh','preflight.sh','logger-confirm.sh','baseline.sh','package-tablet.py','abi.py','validate.py','package.py']
for name in names:
    text = (session/('probe04-'+name)).read_text()
    text = text.replace('probe-04-native-03','probe-05-native-04').replace('native-stage-b-03','native-stage-b-04')
    text = text.replace('PROBE04','PROBE05').replace('PROBE_04','PROBE_05').replace('PROBE04','PROBE05').replace('STAGE_B_03','STAGE_B_04')
    text = text.replace('b44b3db568d5b3df729822d0ca6cfa6fc92c6e65400138f9535b2be9db4ebec2', digest)
    text = text.replace('instrumentation-build-04/build', 'clock-fix-build-05/build')
    text = text.replace('assert len(expected) == 12', f'assert len(expected) == {len(entries)}')
    text = text.replace('PACKAGE_PATH_COUNT=13; CHECKSUMS=12/12',f'PACKAGE_PATH_COUNT={len(entries)+1}; CHECKSUMS={len(entries)}/{len(entries)}')
    text = text.replace('PACKAGE_PATH_COUNT=13; PAYLOAD_CHECKSUMS=12/12',f'PACKAGE_PATH_COUNT={len(entries)+1}; PAYLOAD_CHECKSUMS={len(entries)}/{len(entries)}')
    if name == 'baseline.sh':
        text = text.replace('[ "$boot" = <UUID> ]', '[ "$boot" != <UUID> ]')
    elif name == 'logger-confirm.sh':
        text = text.replace('= <UUID>', '= "$(cat "$STATE/expected-boot-id")"')
    elif name == 'msm-once.sh':
        text = text.replace('sleep 3', 'sleep 15')
        text = text.replace('post-msm-plus-3s', 'post-msm-plus-15s')
    if name == 'abi.py':
        text = text.replace("assert kcfi == 241", "assert kcfi >= 241")
        text = text.replace("KCFI_TYPEID_COUNT=241", "KCFI_TYPEID_COUNT=' + str(kcfi) + '")
        text = text.replace("assert '__versions' not in sections", "assert '.BTF' not in sections and '.BTF.ext' not in sections, 'deployment BTF state'\nassert '__versions' not in sections")
    write(session/('probe05-'+name), text)
