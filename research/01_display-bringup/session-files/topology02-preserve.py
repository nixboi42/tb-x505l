"""Preserve completed static evidence without touching sources or stock tree."""
from pathlib import Path
import json,hashlib,zipfile,subprocess,re
base=Path.cwd();out=base/'outputs/clock-topology-investigation-02';stock=Path('/mnt/c/Users/user/Downloads/TB-X505L_USR_S001149_2210181723_Q00015_ROW/image')
source=Path('/home/user/tbx505x/session-2026-09-27/dsi-video-build-10/source')
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(4*1024*1024),b''):h.update(b)
 return h.hexdigest()
def save(p,b):
 with p.open('xb') as f:f.write(b)
inv=json.loads((out/'stock-firmware/INVENTORY.json').read_text());assert len(inv)==55
assert {str(p.relative_to(stock)) for p in stock.rglob('*') if p.is_file()}=={row['path'] for row in inv}
verified=[]
for row in inv:
 p=stock/row['path'];s=p.stat();assert s.st_size==row['bytes'] and s.st_mtime_ns==row['mtime_ns'],row['path']
 if 'sha256' in row:assert digest(p)==row['sha256'];verified.append(row['path'])
required=['00-SUMMARY','PHY_DIVIDER_AUDIT','QUALCOMM_REFERENCE_COMPARISON','CURRENT_TOPOLOGY_PROVENANCE','VALID_RATE_COMBINATIONS','GP_DIV3_ANALYSIS','GCC_BYTE_RCG_OPTIONS','STOCK_RATE_EVIDENCE','BURST_RATE_MODEL','NON_BURST_ANALYSIS','BLANKING_AB_ANALYSIS','NEXT_EXPERIMENT']
required+=['stock-firmware/'+n for n in ['STOCK_FW_INVENTORY','STOCK_BUILD_ID','STOCK_DTB_ANALYSIS','STOCK_PANEL','STOCK_VIDEO_TIMING','STOCK_DSI_MODE','STOCK_CLOCKS','STOCK_PHY','STOCK_KERNEL_DRIVER','STOCK_BOOTLOADER_DISPLAY','STOCK_VS_CURRENT_DSI','STOCK_IMPLICATIONS','PHY_MAPPING_PROOF']]
assert all((out/(name+'.md')).is_file() for name in required)
proof=json.loads((out/'stock-firmware/PHY_MAPPING_PROOF.json').read_text());assert proof['candidate_count']==63
assert [m['index'] for m in proof['mapping'] if m['different']]==[4,5,6]
phyhash=digest(source/'drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c');assert phyhash==proof['source_sha256']=='dbf49b51c35fdf7e041744a1972f3a8ceae5f05edcab15b2e727c6045ec3b113'
diff=subprocess.run(['git','diff','--binary'],cwd=source,capture_output=True,check=True);diffhash=hashlib.sha256(diff.stdout).hexdigest();assert diffhash=='cd17e65860ef45baf9b5e5cf2592aae1a24bb6bf6bac6106cb75f60ea925f6e2'
check=json.loads((out/'UNAPPLIED_PATCH_STATIC_CHECK.json').read_text());assert check['applied']==False and check['returncode']==0 and digest(out/'UNAPPLIED-stock-phy-timings.patch')==check['patch_sha256']
save(out/'PRESERVATION_VERIFICATION.json',(json.dumps(dict(stock_original_file_count=55,names_sizes_mtimes='PASS',original_content_hashes_rechecked=verified,required_reports='PASS',phy_mapping='PASS',accepted_phy_sha256=phyhash,tracked_diff_sha256=diffhash,source_unchanged=True,patch_applied=False,tablet_access=False,build=False,decision='COPY_STOCK_PHY_TIMING_TEST'),indent=2)+'\n').encode())
# Manifest compact archive inputs; raw ext4 derivatives intentionally remain local.
files=[p for p in sorted(out.rglob('*')) if p.is_file() and p.suffix!='.ext4' and p.name!='SHA256SUMS']
lines=[digest(p)+'  '+str(p.relative_to(out)) for p in files]
save(out/'SHA256SUMS',('\n'.join(lines)+'\n').encode())
files.append(out/'SHA256SUMS')
archive=out.parent/'clock-topology-investigation-02-evidence.zip';assert not archive.exists()
with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in files:z.write(p,'clock-topology-investigation-02/'+str(p.relative_to(out)))
 for p in sorted((base/'session-files').glob('topology02-*')):
  if p.is_file():z.write(p,'_analysis-tools/'+p.name)
with zipfile.ZipFile(archive) as z:assert z.testzip() is None
sha=digest(archive);save(archive.with_suffix('.zip.sha256'),(sha+'  '+archive.name+'\n').encode())
print(json.dumps(dict(result='STATIC_INVESTIGATION_COMPLETE',archive=str(archive),archive_sha256=sha,archive_bytes=archive.stat().st_size,manifest_file_count=len(files)-1,source_unchanged=True,stock_unchanged=True,decision='COPY_STOCK_PHY_TIMING_TEST'),indent=2),flush=True)
