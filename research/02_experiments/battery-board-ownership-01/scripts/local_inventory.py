from pathlib import Path
import hashlib,json,re,zipfile
ROOT=Path(__file__).resolve().parents[1]; PROJECT=ROOT.parents[1]
pattern=re.compile(r'chip.?level.?repair|schematic|board.?view|LLG35003|lxf_p400_b01|p400_pcb|SMB1355|PMI632|charger|USB|pogo|dock',re.I)
paths=[]
for inv in ['project-files.txt','downloads-files.txt']:
 text=(ROOT/'queries'/inv).read_text(encoding='utf-8-sig')
 for line in text.splitlines():
  p=Path(line)
  if not p.is_absolute(): p=PROJECT/p
  if p.suffix.lower() in ['.zip','.rar','.7z','.pdf','.brd','.bdv','.bom','.xls','.xlsx']:
   paths.append(p)
records=[]
for p in sorted(set(paths)):
 if not p.exists(): continue
 rec={'file':str(p),'bytes':p.stat().st_size}
 if p.suffix.lower()=='.zip':
  try:
   with zipfile.ZipFile(p) as z:
    rec['entry_count']=len(z.infolist())
    rec['matching_names']=[i.filename for i in z.infolist() if pattern.search(i.filename)]
    rec['document_names']=[i.filename for i in z.infolist() if Path(i.filename).suffix.lower() in ['.pdf','.brd','.bdv','.xls','.xlsx','.bom']]
  except Exception as e: rec['error']=str(e)
 records.append(rec)
(ROOT/'queries/local-archives-documents.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
prior=[]
for name in ['battery-bringup-01','battery-bringup-02']+['battery-driver-port-%02d'%i for i in range(1,6)]:
 d=PROJECT/'outputs'/name
 manifests=list(d.glob('FILE_SHA256SUMS'))
 for manifest in manifests:
  checked=0; failures=[]
  for line in manifest.read_text(encoding='utf-8-sig').splitlines():
   match=re.match(r'^([a-fA-F0-9]{64})\s+\*?(.+)$',line)
   if not match: continue
   digest, rel=match.groups(); p=d/rel; checked+=1
   if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=digest.lower(): failures.append(rel)
  prior.append({'manifest':str(manifest),'checked':checked,'failures':failures,'sha256':hashlib.sha256(manifest.read_bytes()).hexdigest()})
(ROOT/'queries/prior-manifest-verification.json').write_text(json.dumps(prior,indent=2),encoding='utf-8')
print(json.dumps({'local_documents_archives':len(records),'prior_manifests':prior},indent=2))
