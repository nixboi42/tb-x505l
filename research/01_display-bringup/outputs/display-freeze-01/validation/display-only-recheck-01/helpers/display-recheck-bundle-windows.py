"""Seal existing local evidence without WSL, tablet access, or overwrites."""
import hashlib
import json
from pathlib import Path
import tarfile

root = Path.cwd() / 'outputs/display-freeze-01'
area = root / 'validation/display-only-recheck-01'
bundle = root / 'DISPLAY_ONLY_RECHECK_01_EVIDENCE.tar.gz'
receipt = root / 'DISPLAY_ONLY_RECHECK_01_EVIDENCE.tar.gz.sha256'
manifest = area / 'SHA256SUMS'

def digest_file(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

for required in ['RESULT.md', 'BOOT1_RESULT.md', 'BOOT2_RESULT.md',
                 'SCREEN_OBSERVATION.md', 'REMAINING_ISSUES.md',
                 'VERIFICATION.json', 'boot1-tablet-state.tar.gz',
                 'boot2-tablet-state.tar.gz', 'boot1-kernel-live.txt',
                 'boot2-kernel-live.txt']:
    assert (area / required).stat().st_size > 0, required
assert not bundle.exists() and not receipt.exists() and not manifest.exists()
files = sorted(p for p in area.rglob('*') if p.is_file())
assert all(not p.is_symlink() for p in files)
entries = {p.relative_to(area).as_posix(): digest_file(p) for p in files}
with manifest.open('x', encoding='utf-8', newline='\n') as stream:
    for name, value in entries.items():
        stream.write(f'{value}  ./{name}\n')
for name, value in entries.items():
    assert digest_file(area / name) == value, name
prefix = area.relative_to(root).as_posix()
with bundle.open('xb') as output:
    with tarfile.open(fileobj=output, mode='w:gz') as archive:
        archive.add(area, arcname=prefix)
with tarfile.open(bundle, 'r:gz') as archive:
    members = {m.name: m for m in archive.getmembers() if m.isfile()}
    assert set(members) == {f'{prefix}/{n}' for n in entries} | {f'{prefix}/SHA256SUMS'}
    for name, value in entries.items():
        with archive.extractfile(members[f'{prefix}/{name}']) as stream:
            assert hashlib.file_digest(stream, 'sha256').hexdigest() == value, name
    with archive.extractfile(members[f'{prefix}/SHA256SUMS']) as stream:
        assert hashlib.file_digest(stream, 'sha256').hexdigest() == digest_file(manifest)
value = digest_file(bundle)
with receipt.open('x', encoding='utf-8', newline='\n') as stream:
    stream.write(f'{value}  {bundle.name}\n')
assert digest_file(bundle) == value
print(json.dumps({'bundle': str(bundle), 'sha256': value,
                  'evidence_files': len(entries), 'all_archive_hashes_verified': True}, indent=2))
