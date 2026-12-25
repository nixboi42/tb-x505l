import hashlib,json,pathlib,struct,tarfile
r=pathlib.Path('outputs/display-permanent-01')
a=r/'KNOWN_GOOD_PACKAGE.tar.gz'
assert hashlib.sha256(a.read_bytes()).hexdigest()=='81268857338521071aa19dfb174e2173591de408c3757f5f72df4bdf75f1baf1'
with tarfile.open(a) as t:
 for m in t.getmembers():
  assert not m.name.startswith('/') and '..' not in pathlib.PurePosixPath(m.name).parts and m.isfile()
 t.extractall(r)
p=r/'package'
for line in (p/'SHA256SUMS').read_text().splitlines():
 h,n=line.split(None,1); assert hashlib.sha256((p/n.lstrip('*')).read_bytes()).hexdigest()==h,n
rows=[]
for f in sorted((p/'payload/modules').glob('*.ko')):
 b=f.read_bytes(); assert b[:6]==b'\x7fELF\x02\x01' and struct.unpack_from('<H',b,18)[0]==183
 off=struct.unpack_from('<Q',b,40)[0]; es,num,si=struct.unpack_from('<HHH',b,58)
 hs=[struct.unpack_from('<IIQQQQIIQQ',b,off+i*es) for i in range(num)]
 names=b[hs[si][4]:hs[si][4]+hs[si][5]]
 def st(x,o):return x[o:x.index(b'\0',o)].decode()
 sec={st(names,h[0]):h for h in hs}
 assert sec['.gnu.linkonce.this_module'][5]==0x500
 assert '__versions' not in sec
 m=sec['.modinfo']; items=b[m[4]:m[4]+m[5]].split(b'\0')
 assert b'vermagic=7.1.3-msm89x7 SMP preempt mod_unload aarch64' in items
 sy=sec['.symtab']; ss=hs[sy[6]]; symnames=b[ss[4]:ss[4]+ss[5]]; init_seen=False; kcfi=0
 for j in range(sy[4],sy[4]+sy[5],sy[9]):
  name,info,other,idx,v,sz=struct.unpack_from('<IBBHQQ',b,j); name=st(symnames,name)
  kcfi+=name.startswith('__kcfi_typeid_')
  if name=='init_module':
   init_seen=True; assert v>=4; hsec=hs[idx]; assert b[hsec[4]+v-4:hsec[4]+v]==bytes.fromhex('3530bb6f')
 if f.name in ('msm.ko','panel-inx-ili9881c-800p.ko'):assert init_seen
 h=hashlib.sha256(b).hexdigest()
 rows.append({'file':f.name,'sha256':h,'this_module':'0x500','KCFI_init':'0x6fbb3035' if init_seen else 'no init entry','KCFI_typeids':kcfi,'MODVERSIONS':'disabled','metadata':[x.decode() for x in items if x.startswith((b'alias=',b'depends=',b'vermagic='))]})
assert rows[0]['sha256']=='cdae6297c19428f9421bbaaf831745b871396dd7a8fb2219079468c8a918ff74'
report=json.dumps({'gate':'PASS','modules':rows},indent=2)
(r/'ARTIFACT_ABI_GATE.json').write_text(report)
print('PASS: exact package, three AArch64 modules, this_module=0x500, vermagic/MODVERSIONS/KCFI verified')
