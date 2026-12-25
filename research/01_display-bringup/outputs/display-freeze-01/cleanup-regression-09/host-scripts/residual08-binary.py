from pathlib import Path
import struct,hashlib,json,subprocess,re
out=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-08/binary-focused';out.mkdir()
paths={'working':out.parent.parent/'cleanup-regression-07/msm.unstripped.ko','clean':out.parent.parent/'build/msm.ko'}
expected={'working':'7f991c4092d7283920bf48e71b21e74501178d887b06b6a55b2a7963e6e8eb73','clean':'03e6215e182195bf99d67ed5c34471b08796f45c1a9423e875bb058d09c8473a'}
def elf(p):
 b=p.read_bytes();offset=struct.unpack_from('<Q',b,40)[0];stride,count,idx=struct.unpack_from('<HHH',b,58)
 hs=[struct.unpack_from('<IIQQQQIIQQ',b,offset+i*stride) for i in range(count)]
 names=b[hs[idx][4]:hs[idx][4]+hs[idx][5]]
 def cs(x,i):return x[i:x.index(b'\0',i)].decode()
 sec=[{'name':cs(names,h[0]),'type':h[1],'flags':h[2],'offset':h[4],'size':h[5],'link':h[6],'info':h[7],'align':h[8],'entsize':h[9]} for h in hs]
 si=next(i for i,s in enumerate(sec) if s['name']=='.symtab');s=sec[si];strings=sec[s['link']];st=b[strings['offset']:strings['offset']+strings['size']]
 syms=[]
 for x in range(s['offset'],s['offset']+s['size'],s['entsize']):
  n,info,other,idx,v,z=struct.unpack_from('<IBBHQQ',b,x);syms.append({'name':cs(st,n),'type':info&15,'binding':info>>4,'section':idx,'value':v,'size':z})
 rel=[]
 for s in sec:
  if s['type']!=4:continue
  for x in range(s['offset'],s['offset']+s['size'],s['entsize']):
   pos,info,add=struct.unpack_from('<QQq',b,x);sym=syms[info>>32]
   rel.append({'section':s['info'],'offset':pos,'type':info&0xffffffff,'symbol':sym['name'],'addend':add})
 bysection={}
 for r in rel:bysection.setdefault(r['section'],[]).append(r)
 functions={}
 for s in syms:
  if s['type']!=2 or not s['size'] or s['section']>=len(sec):continue
  q=sec[s['section']];data=bytearray(b[q['offset']+s['value']:q['offset']+s['value']+s['size']]);rs=[]
  for r in bysection.get(s['section'],[]):
   if r['section']==s['section'] and s['value']<=r['offset']<s['value']+s['size']:
    t=r['offset']-s['value'];data[t:t+4]=b'\0'*4;rs.append({**r,'offset':t,'section':q['name']})
  functions[s['name']]={**s,'section':q['name'],'normalized_SHA256':hashlib.sha256(data).hexdigest(),'relocations':rs}
 return b,sec,syms,rel,functions
all={}
for tag,p in paths.items():
 b,sec,syms,rel,fns=elf(p);assert hashlib.sha256(b).hexdigest()==expected[tag]
 all[tag]={'bytes':len(b),'SHA256':expected[tag],'sections':sec,'symbols':syms,'relocation_count':len(rel),'functions':fns}
 for command,suffix in [(['llvm-readelf-22','-SW'],'sections'),(['llvm-nm-22','-S','-n'],'symbols'),(['llvm-objdump-22','-dr','--no-show-raw-insn'],'disassembly')]:
  data=subprocess.check_output(command+[str(p)])
  with (out/(tag+'-'+suffix+'.txt')).open('xb') as f:f.write(data)
diff=[]
wf=all['working']['functions'];cf=all['clean']['functions']
for n in sorted(set(wf)|set(cf)):
 w=wf.get(n);c=cf.get(n)
 if w==c:continue
 diff.append({'name':n,'working_size':w['size'] if w else None,'clean_size':c['size'] if c else None,'working_address':w['value'] if w else None,'clean_address':c['value'] if c else None,'relocation_masked_bytes_equal':bool(w and c and w['normalized_SHA256']==c['normalized_SHA256']),'relocations_equal':bool(w and c and w['relocations']==c['relocations'])})
with (out/'BINARY_INDEX.json').open('x') as f:json.dump(all,f,indent=2)
with (out/'FUNCTION_DIFFERENCES.json').open('x') as f:json.dump(diff,f,indent=2)
print('Sizes:',[(n,x['bytes']) for n,x in all.items()]);print('Function deltas:',len(diff),'instruction-byte changes:',sum(not x['relocation_masked_bytes_equal'] for x in diff))
print(json.dumps([x for x in diff if re.search('dsi|pll|phy|intf|video',x['name']) and not x['relocation_masked_bytes_equal']],indent=2))
