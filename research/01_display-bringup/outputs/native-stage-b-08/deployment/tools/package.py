#!/usr/bin/env python3
import hashlib, pathlib, stat
root = pathlib.Path(__file__).resolve().parent.parent
pkg = root / 'package'
expected = {}
for line in (pkg/'SHA256SUMS').read_text().splitlines():
    digest, name = line.split('  ', 1)
    expected[name.removeprefix('./')] = digest
assert len(expected) == 16
files = [p for p in pkg.rglob('*') if p.is_file()]
assert {p.relative_to(pkg).as_posix() for p in files} == set(expected) | {'SHA256SUMS'}, 'package path set'
for p in pkg.rglob('*'):
    assert not p.is_symlink(), 'symlink'
    assert p.name not in ('Image', 'boot.img'), 'forbidden boot payload'
for name, digest in sorted(expected.items()):
    p = pkg/name
    assert hashlib.sha256(p.read_bytes()).hexdigest() == digest, name
    assert stat.S_IMODE(p.stat().st_mode) == 0o644, 'package mode ' + name
    print(digest, oct(stat.S_IMODE(p.stat().st_mode)), p.stat().st_size, name)
for line in (root/'TOOLS.sha256').read_text().splitlines():
    digest, name = line.split('  ',1)
    p = root/name.removeprefix('./')
    assert not p.is_symlink()
    assert hashlib.sha256(p.read_bytes()).hexdigest() == digest, name
    if p.suffix in ('.sh', '.py'): assert stat.S_IMODE(p.stat().st_mode) == 0o755, name
print('PACKAGE_PATH_COUNT=17; PAYLOAD_CHECKSUMS=16/16; TOOLS_CHECKSUMS=PASS; NO_IMAGE_NO_BOOT_IMG; PACKAGE_PASS')
