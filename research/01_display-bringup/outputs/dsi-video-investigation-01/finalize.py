"""Validate report deliverables and generate a new, non-overwriting report bundle."""
import hashlib
import tarfile
from pathlib import Path

out = Path(__file__).resolve().parent
required = ['00-SUMMARY', 'STATUS_DECODE', 'DSI_VIDEO_STATUS_DECODE', 'FIFO_TOPOLOGY',
            'TIMEOUT_ANALYSIS', 'VIDEO_TIMING_DECODE', 'STOCK_VIDEO_COMPARISON',
            'BANDWIDTH_ANALYSIS', 'MODE_FLAGS', 'PACKETIZATION', 'CLOCK_RELATIONSHIP',
            'FORMAT_ANALYSIS', 'FETCH_FIELD', 'FRAMEBUFFER_CONTENTS', 'GREEN_POINT',
            'NEXT_EXPERIMENT', 'PROVENANCE']
for stem in required:
    path = out / (stem + '.md')
    assert path.is_file() and path.stat().st_size > 100, path
assert (out / 'CALCULATIONS.json').is_file()
assert (out / 'INPUT_SHA256.json').is_file()
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
manifest = out / 'SHA256SUMS'
assert not manifest.exists(), 'Do not overwrite a finalized manifest'
files = sorted(p for p in out.iterdir() if p.is_file())
manifest.write_text(''.join(f'{sha(p)}  {p.name}\n' for p in files), encoding='utf-8')
archive = out.parent / 'dsi-video-investigation-01-report.tar.gz'
assert not archive.exists(), 'Do not overwrite an earlier bundle'
with archive.open('xb') as stream:
    with tarfile.open(fileobj=stream, mode='w:gz') as tar:
        tar.add(out, arcname=out.name)
with tarfile.open(archive, 'r:gz') as tar:
    members = [m for m in tar.getmembers() if m.isfile()]
    assert len(members) == len(files)+1
    for m in members:
        assert hashlib.sha256(tar.extractfile(m).read()).hexdigest() == sha(out / Path(m.name).name)
receipt = archive.with_name(archive.name + '.sha256')
assert not receipt.exists()
digest = sha(archive)
receipt.write_text(f'{digest}  {archive.name}\n', encoding='utf-8')
print(f'DELIVERABLES_PASS: {len(required)} reports; {len(members)} files verified in bundle')
print(f'BUNDLE_SHA256: {digest}')
