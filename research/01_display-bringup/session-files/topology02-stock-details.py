"""Analyze extracted FDTs and stock binaries; exclusive analysis outputs only."""
from pathlib import Path
import struct,json,hashlib,re,subprocess
root=Path.cwd(); out=root/'outputs/clock-topology-investigation-02/stock-firmware'
stock=Path('/mnt/c/Users/user/Downloads/TB-X505L_USR_S001149_2210181723_Q00015_ROW/image')
def save(p,b):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
def js(p,d):save(p,(json.dumps(d,indent=2)+'\n').encode())
def parse(raw):
 _,total,off,strings,*_=struct.unpack_from('>10I',raw)
 pos=off;stack=[];nodes={}
 while pos<total:
  token=struct.unpack_from('>I',raw,pos)[0];pos+=4
  if token==1:
   end=raw.index(0,pos);name=raw[pos:end].decode();pos=(end+4)&~3
   stack.append(name);nodes['/'+ '/'.join(stack[1:])]={}
  elif token==2:stack.pop()
  elif token==3:
   size,idx=struct.unpack_from('>II',raw,pos);pos+=8
   end=raw.index(0,strings+idx);name=raw[strings+idx:end].decode()
   nodes['/'+'/'.join(stack[1:])][name]=raw[pos:pos+size];pos=(pos+size+3)&~3
  elif token==4:pass
  elif token==9:break
  else:raise ValueError(token)
 return nodes
def represent(v):
 if not v:return {'boolean':True}
 if v[-1:]==b'\0' and all(x in (0,9,10,13) or 32<=x<=126 for x in v):return {'strings':v[:-1].decode().split('\0')}
 d={'hex':v.hex()}
 if len(v)%4==0:d['cells']=list(struct.unpack('>'+str(len(v)//4)+'I',v))
 return d
panels=[];search=[];boards=[];groups={};kernels=[]
for ent in json.loads((out/'FDT_INDEX.json').read_text()):
 nodes=parse((out/ent['dtb']).read_bytes())
 boards.append(dict(dtb=ent['dtb'],sha256=ent['sha256'],root={k:represent(v) for k,v in nodes['/'].items()}))
 for path,props in nodes.items():
  for k,v in props.items():
   if re.search(r'(?i)(clockrate|bit.clock|bitclk|byte.clk|pixel.clk|clk.rate|dsi.clock|link.frequency|12nm|sdm439|preferred.primary|panel.supply)',k+' '+str(represent(v))):
    search.append(dict(dtb=ent['dtb'],path=path,property=k,value=represent(v)))
  if path.endswith('/qcom,mdss_dsi_inx_ili9881c_800p_video') and 'qcom,mdss-dsi-panel-name' in props:
   p={k:represent(v) for k,v in props.items()}
   semantic={k:v.hex() for k,v in props.items() if k not in ('phandle','qcom,mdss-dsi-panel-controller')}
   h=hashlib.sha256(json.dumps(semantic,sort_keys=True).encode()).hexdigest()
   panels.append(dict(dtb=ent['dtb'],path=path,semantic_sha256=h,properties=p))
   groups.setdefault(h,[]).append(ent['dtb'])
   if len(panels)==1:
    for key in ['qcom,mdss-dsi-on-command','qcom,mdss-dsi-off-command']:
     data=props[key];commands=[];pos=0
     while pos<len(data):
      typ,last,vc,ack,wait=data[pos:pos+5];length=struct.unpack_from('>H',data,pos+5)[0]
      payload=data[pos+7:pos+7+length];assert len(payload)==length
      commands.append(dict(ordinal=len(commands)+1,type=hex(typ),last=last,vc=vc,ack=ack,wait_ms=wait,length=length,payload=payload.hex()))
      pos+=7+length
     assert pos==len(data)
     js(out/('STOCK_'+('ON' if 'on-command' in key else 'OFF')+'_COMMANDS.json'),commands)
     save(out/('STOCK_'+('ON' if 'on-command' in key else 'OFF')+'_COMMANDS.bin'),data)
js(out/'PANEL_CANDIDATES.json',panels);js(out/'PANEL_GROUPS.json',groups)
js(out/'DT_ROOT_IDENTITIES.json',boards);js(out/'DT_CLOCK_SEARCH.json',search)
for label,p in [('bootloader',stock/'emmc_appsboot.mbn'),('stock-kernel',out/'boot/boot/kernel.decompressed')]:
 data=p.read_bytes();hits=[]
 for m in re.finditer(rb'[\x20-\x7e]{5,}',data):
  s=m.group()
  if re.search(rb'(?i)(ili9881|inx|dsi.*(12nm|pll|byte|pixel|clock|clk|lane|panel)|12nm|burst.mode|800.*1280|lxf.p400)',s):hits.append(dict(offset=m.start(),text=s.decode()))
 js(out/(label+'-strings.json'),hits)
print(json.dumps(dict(panel_candidates=len(panels),semantic_groups={k:len(v) for k,v in groups.items()},clock_search_hits=len(search)),indent=2),flush=True)
# Sparse conversion: exclusive generated raw image; original is read-only.
for name in ['vendor','system','lenovocust']:
 src=stock/(name+'.img');dst=out/'filesystem-images'/(name+'.ext4')
 with src.open('rb') as f:
  magic,major,minor,fh,ch,block,blocks,chunks,crc=struct.unpack('<IHHHHIIII',f.read(28))
  assert magic==0xed26ff3a and major==1 and fh>=28 and ch>=12
  f.seek(fh);dst.parent.mkdir(exist_ok=True)
  with dst.open('xb') as g:
   for _ in range(chunks):
    kind,reserved,nblocks,total=struct.unpack('<HHII',f.read(12));f.read(ch-12)
    size=nblocks*block
    if kind==0xcac1:
     assert total==ch+size
     remaining=size
     while remaining:
      b=f.read(min(4*1024*1024,remaining));assert b;g.write(b);remaining-=len(b)
    elif kind==0xcac2:
     assert total==ch+4;fill=f.read(4);piece=fill*(min(size,4*1024*1024)//4)
     remaining=size
     while remaining:n=min(remaining,len(piece));g.write(piece[:n]);remaining-=n
    elif kind==0xcac3:
     assert total==ch;g.seek(size,1)
    elif kind==0xcac4:f.read(total-ch)
    else:raise ValueError(hex(kind))
   g.truncate(blocks*block);assert g.tell()==blocks*block or dst.stat().st_size==blocks*block
  print('SPARSE_CONVERTED',name,blocks*block,flush=True)
  meta=subprocess.run(['debugfs','-R','stats',str(dst)],capture_output=True)
  save(out/'filesystem-images'/(name+'-stats.txt'),meta.stdout+meta.stderr)
  if name=='vendor':wanted=['/build.prop','/etc','/lib/modules','/lib64/modules']
  elif name=='system':wanted=['/build.prop','/system/build.prop','/etc','/system/etc','/init.rc','/init.environ.rc']
  else:wanted=['/build.prop','/etc']
  for path in wanted:
   dest=out/'filesystem-extracted'/name/path.lstrip('/');dest.parent.mkdir(parents=True,exist_ok=True)
   # rdump supports files and directories; no filesystem mount, no -w.
   r=subprocess.run(['debugfs','-R',f'rdump {path} {dest.parent}',str(dst)],capture_output=True)
   save(out/'filesystem-images'/(name+'-'+path.strip('/').replace('/','_')+'-extract.txt'),r.stdout+r.stderr)
print('DETAIL_EXTRACTION_COMPLETE',flush=True)
