import importlib.util,json,pathlib,re,struct,zlib,hashlib
R=pathlib.Path(__file__).resolve().parents[1];P=R.parent/'battery-bringup-01'
spec=importlib.util.spec_from_file_location('fdt',P/'scripts/fdt-evidence.py');f=importlib.util.module_from_spec(spec);spec.loader.exec_module(f);f.ROOT=R
candidates=[]
for name in ['boot.img','dtbo.img','recovery.img']:
 b=(R/'firmware/x505x/image'/name).read_bytes();pos=0;index=0
 while True:
  off=b.find(f.MAGIC,pos)
  if off<0:break
  pos=off+4
  try:
   size=struct.unpack_from('>I',b,off+4)[0]
   if not 40<=size<=len(b)-off:continue
   tree=b[off:off+size];f.parse(tree)
  except (AssertionError,ValueError,IndexError,UnicodeDecodeError,struct.error):continue
  dest=R/'dt/x505x'/name[:-4]/('candidate-%03d'%index)
  candidates.append({'source':name,'offset':off,**f.save(tree,dest)})
  index+=1;pos=off+size
 print(name,index)
 if name=='boot.img':
  size=struct.unpack_from('<I',b,8)[0];page=struct.unpack_from('<I',b,36)[0];k=b[page:page+size]
  dec=zlib.decompressobj(16+zlib.MAX_WBITS);k=dec.decompress(k)+dec.flush()
  (R/'dt/x505x/boot-kernel-decompressed.bin').write_bytes(k)
  a=k.find(b'IKCFG_ST');e=k.find(b'IKCFG_ED',a)
  if a>=0 and e>a:(R/'dt/x505x/stock.config').write_bytes(zlib.decompress(k[a+8:e],16+zlib.MAX_WBITS))
  s=[x.decode('ascii','replace') for x in re.findall(rb'[\x20-\x7e]{6,}',k) if re.search(rb'Linux version|qpnp.qg|qpnp.smb5|pmi632_charger|battery.atl|battery.lwn',x,re.I)]
  (R/'dt/x505x/kernel-identity-power-strings.txt').write_text('\n'.join(s),encoding='utf-8')
(R/'dt/x505x/candidates.json').write_text(json.dumps(candidates,indent=2),encoding='utf-8')
lc=json.loads((P/'dt-candidates.json').read_text(encoding='utf-8'))
rows=[]
for x in candidates:
 rel=x['artifact'].replace('dt\\x505x\\','stock\\')
 match=next((c for c in lc if c['artifact']==rel),None)
 rows.append({'x505x_artifact':x['artifact'],'source':x['source'],'identity':x['identity'],'x505x_sha256':x['sha256'],'x505l_artifact':match['artifact'] if match else None,'x505l_sha256':match['sha256'] if match else None,'exact_dtb_bytes_identical':bool(match and x['sha256']==match['sha256'])})
(R/'raw/x505x-x505l-candidate-comparison.json').write_text(json.dumps(rows,indent=2),encoding='utf-8')
print('TOTAL',len(candidates),'EXACT_BYTE_MATCH',sum(x['exact_dtb_bytes_identical'] for x in rows))
print('\n'.join(s))
