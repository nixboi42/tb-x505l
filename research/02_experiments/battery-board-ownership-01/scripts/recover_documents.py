"""Fetch only public documentary URLs. No login, gate bypass, or executables."""
from pathlib import Path
import concurrent.futures, datetime, hashlib, json, urllib.request, urllib.error
ROOT = Path(__file__).resolve().parents[1]
URLS = {
 'halab-chip-detail': 'https://support.halabtech.com/index.php?a=downloads&b=file&id=641497',
 'halab-schematic-download': 'https://support.halabtech.com/index.php?a=downloads&b=file&c=download&id=197858',
 'firmwaredrive-schematic-download': 'https://firmwaredrive.com/index.php?a=downloads&b=file&c=download&id=60646',
 'easy-circuit-listing': 'https://forum.imeisource.com/threads/lenovo_tb-x505_circuit_schematic-zip-easy-firmware-update.90617/post-242199',
 'easy-bom-listing': 'https://forum.imeisource.com/threads/lenovo_tb-x505_pcba_sbom-zip-easy-firmware-update.90625/post-242207',
 'easy-cad-listing': 'https://forum.imeisource.com/threads/lenovo_tb-x505_mb_cad-zip-easy-firmware-update.90624/post-242206',
 'fcc-index': 'https://fcc.report/FCC-ID/O57TBX505F/',
 'fcc-photos-4255889': 'https://fcc.report/FCC-ID/O57TBX505F/4255889.pdf',
}
def fetch(item):
 name, url = item
 rec = {'name':name, 'requested_url':url, 'retrieved_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  req=urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0 documentary-research'})
  try:
   response=urllib.request.urlopen(req, timeout=25)
  except urllib.error.HTTPError as e:
   response=e
  with response:
   data=response.read(20*1024*1024+1)
   if len(data)>20*1024*1024: raise ValueError('Document exceeds 20 MiB capture limit')
   rec.update(status=response.code, final_url=response.url, content_type=response.headers.get('Content-Type'),bytes=len(data))
  suffix='.pdf' if data.startswith(b'%PDF-') else '.zip' if data.startswith(b'PK\x03\x04') else '.html'
  target=ROOT/('documents' if suffix in ('.pdf','.zip') else 'raw')/(name+suffix)
  target.write_bytes(data)
  rec.update(file=str(target.relative_to(ROOT)), sha256=hashlib.sha256(data).hexdigest())
 except Exception as e:
  rec['error']=str(e)
 return rec
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
  records=list(pool.map(fetch, URLS.items()))
 (ROOT/'raw/download-receipt.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
 print(json.dumps(records,indent=2))
