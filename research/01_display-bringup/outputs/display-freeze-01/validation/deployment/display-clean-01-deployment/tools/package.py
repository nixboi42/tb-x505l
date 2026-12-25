#!/usr/bin/env python3
import hashlib, pathlib, stat
root = pathlib.Path(__file__).resolve().parent.parent
pkg = root / 'package'
expected = {}
for line in (pkg/'SHA256SUMS').read_text().splitlines():
    digest, name = line.split('  ', 1)
    expected[name] = digest
assert len(expected) == 8
files = {p.relative_to(pkg).as_posix() for p in pkg.rglob('*') if p.is_file()}
assert files == set(expected) | {'SHA256SUMS', 'PAYLOAD_MANIFEST.tsv'}, files
for p in pkg.rglob('*'):
    assert not p.is_symlink()
    assert p.name not in ('Image', 'boot.img', 'initramfs', 'vmlinux')
for name, digest in expected.items():
    p = pkg/name
    assert hashlib.sha256(p.read_bytes()).hexdigest() == digest, name
    assert stat.S_IMODE(p.stat().st_mode) == 0o644, (name, oct(stat.S_IMODE(p.stat().st_mode)))
payload = {}
for line in (pkg/'PAYLOAD_MANIFEST.tsv').read_text().splitlines()[1:]:
    name, size, digest = line.split('\t')
    p = pkg/name
    assert p.stat().st_size == int(size)
    assert hashlib.sha256(p.read_bytes()).hexdigest() == digest
    payload[name] = digest
assert len(payload) == 4
print('CLEAN_PACKAGE_PATHS_HASHES_MODES_PASS')
