import hashlib,json,pathlib
R=pathlib.Path(__file__).resolve().parents[1]
assert json.loads((R/'raw/final-integrity.json').read_text())['passed']
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
p=R/'BUNDLE_CONTENTS.md'
s=p.read_text().replace('reports;12','reports; 12').replace('files;12','files; 12')
s=s.replace('hashes every output file except itself','hashes every output file except the manifest and its EVIDENCE_SHA256 receipt')
p.write_text(s)
files=sorted(p for p in R.rglob('*') if p.is_file() and p.name not in ('FILE_SHA256SUMS','EVIDENCE_SHA256.txt'))
(R/'FILE_SHA256SUMS').write_text(''.join(f'{sha(p)}  {p.relative_to(R).as_posix()}\n' for p in files))
(R/'EVIDENCE_SHA256.txt').write_text(sha(R/'FILE_SHA256SUMS')+'  FILE_SHA256SUMS\n')
for l in (R/'FILE_SHA256SUMS').read_text().splitlines():
    digest,rel=l.split('  ',1);assert sha(R/rel)==digest
print(json.dumps(dict(output_files=len(files),manifest_sha256=sha(R/'FILE_SHA256SUMS'),sealed=True),indent=2))
