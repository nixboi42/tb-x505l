#!/usr/bin/env python3
import hashlib, pathlib, sys

root = pathlib.Path(sys.argv[1]).resolve()
expected = {}
for line in (root/'SHA256SUMS').read_text().splitlines():
    digest, name = line.split('  ', 1)
    expected[name.removeprefix('./')] = digest
assert len(expected) == 15, 'manifest entry count'
files = [p for p in root.rglob('*') if p.is_file()]
actual = {p.relative_to(root).as_posix() for p in files}
assert actual == set(expected) | {'SHA256SUMS'}, (actual, set(expected))
for p in root.rglob('*'):
    assert not p.is_symlink(), 'symlink'
    assert p.name not in ('Image', 'boot.img'), 'forbidden boot payload'
for name, digest in sorted(expected.items()):
    p = root/name
    assert hashlib.sha256(p.read_bytes()).hexdigest() == digest, name
    print(digest, p.stat().st_size, name)
print('PACKAGE_PATH_COUNT=16; CHECKSUMS=15/15; NO_SYMLINKS; NO_IMAGE_NO_BOOT_IMG; PACKAGE_PASS')
