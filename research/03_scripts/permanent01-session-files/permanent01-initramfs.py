import gzip,hashlib,json,pathlib,struct,subprocess,sys,tarfile
r=pathlib.Path('outputs/display-permanent-01')
if len(sys.argv)==1:
 a=r/'PRE_INSTALL.tar.gz'; assert hashlib.sha256(a.read_bytes()).hexdigest()=='fc296481492b5f617b349a606c2e197749f4c4dd53dcb249cff4fca2bb1ff804'
 with tarfile.open(a) as t:b=t.extractfile('boot/initramfs').read()
 label='OLD'
else:b=pathlib.Path(sys.argv[1]).read_bytes();label=sys.argv[2]
expected={'msm.ko':'cdae6297c19428f9421bbaaf831745b871396dd7a8fb2219079468c8a918ff74','ubwc_config.ko':'397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953','panel-inx-ili9881c-800p.ko':'785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6'}
entries=[]; found={}; configurations={}
def inspect(data,container):
 if data[:2]==b'\x1f\x8b':data=gzip.decompress(data)
 pos=0
 while pos<len(data):
  while pos<len(data) and data[pos]==0:pos+=1
  if pos==len(data):break
  assert data[pos:pos+6] in (b'070701',b'070702'),(container,pos,data[pos:pos+8])
  fields=[int(data[pos+6+i*8:pos+14+i*8],16) for i in range(13)]
  mode,size,ns=fields[1],fields[6],fields[11]
  n=data[pos+110:pos+110+ns-1].decode(); start=(pos+110+ns+3)&~3
  val=data[start:start+size];pos=(start+size+3)&~3
  if n=='TRAILER!!!':continue
  entries.append({'container':container,'path':n,'size':size,'mode':oct(mode)})
  if 'initramfs-extra' in n and size>0 and (val[:2]==b'\x1f\x8b' or val[:6]==b'070701'):
   inspect(val,container+'!'+n)
  leaf=pathlib.PurePosixPath(n).name
  rawname=leaf.removesuffix('.zst').removesuffix('.gz').removesuffix('.xz')
  if rawname in expected:
   raw=val
   if leaf.endswith('.zst'):raw=subprocess.check_output(['zstd','-dc'],input=val)
   if leaf.endswith('.gz'):raw=gzip.decompress(val)
   sha=hashlib.sha256(raw).hexdigest()
   found.setdefault(rawname,[]).append({'container':container,'path':n,'sha256':sha,'fixed':sha==expected[rawname]})
   print('MODULE',n,sha,'FIXED='+str(sha==expected[rawname]))
  if n.endswith(('initramfs.load','modules.dep','modules.softdep')) or '/modprobe.d/' in n:
   configurations[n]=val.decode(errors='replace')
   out=r/(label+'_'+pathlib.PurePosixPath(n).name)
   out.write_bytes(val)
   if n.endswith('initramfs.load') or '/modprobe.d/' in n:print('CONFIG',n,val.decode(errors='replace'))
inspect(b,label)
report={'archive_sha256':hashlib.sha256(b).hexdigest(),'archive_size':len(b),'modules':found,'configurations':configurations,'entries':entries}
(r/(label+'_INITRAMFS_ANALYSIS.json')).write_text(json.dumps(report,indent=2))
if label!='OLD':
 for n in expected:assert len(found.get(n,[]))==1 and found[n][0]['fixed'],(n,found.get(n))
 for n,v in configurations.items():
  if '/modprobe.d/' in n:assert 'blacklist msm' not in v and 'blacklist ubwc_config' not in v
 dep=next(v for n,v in configurations.items() if n.endswith('modules.dep'))
 assert 'panel-inx-ili9881c-800p.ko.zst:' in dep
 assert 'ubwc_config.ko.zst' in next(x for x in dep.splitlines() if '/msm/msm.ko.zst:' in x)
 print('FIXED_INITRAMFS_MODULE_SELECTION_PASS')
print('ENTRIES='+str(len(entries)))
