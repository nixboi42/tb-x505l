"""Read-only stock firmware inventory and boot/FDT extraction.
Output is exclusive-create analysis artifacts; never executes firmware tools.
"""
from pathlib import Path
import hashlib,json,struct,zlib,re,subprocess
stock=Path('/mnt/c/Users/user/Downloads/TB-X505L_USR_S001149_2210181723_Q00015_ROW/image')
out=Path.cwd()/'outputs/clock-topology-investigation-02/stock-firmware'
assert stock.is_dir() and not out.exists()
out.mkdir()
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(4*1024*1024),b''):h.update(b)
 return h.hexdigest()
def save(p,b):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
def j(p,d):save(p,(json.dumps(d,indent=2)+'\n').encode())
inventory=[]
for p in sorted(stock.rglob('*')):
 if not p.is_file():continue
 st=p.stat()
 with p.open('rb') as f:header=f.read(80)
 row=dict(path=str(p.relative_to(stock)),bytes=st.st_size,mtime_ns=st.st_mtime_ns,
  header_hex=header[:40].hex(),magic=header[:8].decode('ascii',errors='backslashreplace'))
 if p.name in ['boot.img','recovery.img','recovery-two-step.img','dtbo.img','emmc_appsboot.mbn','build.prop','build_fingerprint.t','vbmeta.img','sbl1.mbn','devcfg.mbn','rpm.mbn','partition.x','rawprogram_upgrade.x']:
  row['sha256']=digest(p)
 inventory.append(row)
j(out/'INVENTORY.json',inventory)
for n in ['build.prop','build_fingerprint.t','build_thumbprint.t','android-info.t','contents.x','partition.x','rawprogram_upgrade.x']:
 save(out/'metadata'/n,(stock/n).read_bytes())
entries=[];boots=[]
def fdt_scan(data,label):
 pos=0;count=0
 while True:
  pos=data.find(b'\xd0\x0d\xfe\xed',pos)
  if pos<0:break
  off=pos;pos+=4
  if off+40>len(data):continue
  vals=struct.unpack_from('>10I',data,off)
  total,os,ostr,orm,ver,last,bootcp,ss,sz=vals[1:]
  if not(40<=total<=4*1024*1024 and off+total<=len(data) and 16<=ver<=17 and last<=ver and os<total and ostr<total and orm<total and os+sz<=total and ostr+ss<=total):continue
  raw=data[off:off+total];h=hashlib.sha256(raw).hexdigest()
  stem=f'{label}-fdt-{count:03d}-offset-{off:08x}';count+=1
  p=out/'dt'/f'{stem}.dtb';save(p,raw)
  dts=out/'dt'/f'{stem}.dts'
  r=subprocess.run(['dtc','-I','dtb','-O','dts','-o',str(dts),str(p)],capture_output=True)
  assert r.returncode==0,(label,off,r.stderr[-400:])
  save(out/'dt'/f'{stem}.dtc-warnings.txt',r.stderr)
  entries.append(dict(source=label,offset=off,bytes=total,sha256=h,dtb=str(p.relative_to(out)),dts=str(dts.relative_to(out))))
 return count
for n in ['dtbo.img','boot.img','recovery.img','recovery-two-step.img','emmc_appsboot.mbn','devcfg.mbn','sbl1.mbn']:
 data=(stock/n).read_bytes()
 if data[:8]==b'ANDROID!':
  vals=struct.unpack_from('<10I',data,8)
  ks,ka,rs,ra,ss,sa,ta,page,version,os_version=vals
  assert page in (2048,4096,8192,16384) and version<=2
  align=lambda x:(x+page-1)//page*page
  kernel=data[page:page+ks];rd_off=page+align(ks);ramdisk=data[rd_off:rd_off+rs]
  label=n.removesuffix('.img')
  save(out/'boot'/label/'kernel.bin',kernel);save(out/'boot'/label/'ramdisk.bin',ramdisk)
  meta=dict(image=n,kernel_bytes=ks,ramdisk_bytes=rs,second_bytes=ss,page_bytes=page,
    header_version=version,os_version_raw=os_version,name=data[48:64].split(b'\0')[0].decode(errors='replace'),
    cmdline=(data[64:576].split(b'\0')[0]+data[608:1632].split(b'\0')[0]).decode(errors='replace'))
  if version==2:meta['dtb_header_bytes']=struct.unpack_from('<I',data,1648)[0]
  if kernel[:2]==b'\x1f\x8b':
   dec=zlib.decompressobj(31);plain=dec.decompress(kernel);plain+=dec.flush()
   save(out/'boot'/label/'kernel.decompressed',plain)
   meta['kernel_decompressed_bytes']=len(plain);meta['compression']='gzip'
   meta['trailing_compressed_stream_bytes']=len(dec.unused_data)
   meta['linux_version']=[m.decode(errors='replace') for m in re.findall(rb'Linux version [^\x00\n]{1,300}',plain)]
   begin=plain.find(b'IKCFG_ST');end=plain.find(b'IKCFG_ED',begin+8)
   if begin>=0 and end>begin:
    try:save(out/'boot'/label/'kernel.config',zlib.decompress(plain[begin+8:end],31))
    except zlib.error:meta['ikconfig']='UNDECODED'
   fdt_scan(plain,label+'-decompressed')
  else:meta['compression']='NOT_GZIP'
  if ramdisk[:2]==b'\x1f\x8b':save(out/'boot'/label/'ramdisk.cpio',zlib.decompress(ramdisk,31))
  boots.append(meta)
 count=fdt_scan(data,n.replace('.','-'));print('FDT_SCAN',n,count,flush=True)
 if n=='dtbo.img' and data[:4]==bytes.fromhex('d7b7ab1e'):
  magic,total,header,entrysize,count,offset,page,version=struct.unpack_from('>8I',data)
  table=[dict(zip(['dt_size','dt_offset','id','rev','custom0','custom1','custom2','custom3'],struct.unpack_from('>8I',data,offset+i*entrysize))) for i in range(count)]
  j(out/'DTBO_TABLE.json',dict(total=total,header=header,entrysize=entrysize,count=count,page=page,version=version,entries=table))
j(out/'BOOT_IMAGES.json',boots);j(out/'FDT_INDEX.json',entries)
for row in inventory:
 p=stock/row['path'];assert p.stat().st_size==row['bytes'] and p.stat().st_mtime_ns==row['mtime_ns']
j(out/'ORIGINAL_METADATA_UNCHANGED.json',dict(files=len(inventory),size_mtime='PASS',read_only=True))
print(json.dumps(dict(files=len(inventory),fdt_count=len(entries),boot_images=boots),indent=2))
