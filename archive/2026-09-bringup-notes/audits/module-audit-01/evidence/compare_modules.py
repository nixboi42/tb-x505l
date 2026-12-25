from pathlib import Path
import subprocess,re,json,hashlib,collections
base=Path('/work/tbx505x/artifacts/test-bundles/tbx505x-test-bundles/display-cold-01/final-clang22-nobtf')
new=Path('/work/builds/tbx505x/module-audit-01/compare')
paths={'msm':'/work/builds/tbx505x/module-audit-01/repro/drivers/gpu/drm/msm/msm.ko','panel-inx-ili9881c-800p':'/work/builds/tbx505x/module-audit-01/repro/drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.ko','ubwc_config':'/work/builds/tbx505x/module-audit-01/repro/drivers/soc/qcom/ubwc_config.ko'}
def cmd(*x): return subprocess.check_output(x,text=True,errors='replace')
def sections(p):
 s={}
 for line in cmd('readelf','-SW',str(p)).splitlines():
  m=re.match(r'^\s*\[\s*\d+\]\s+(\S+)\s+(\S+)\s+',line)
  if m:s[m.group(1)]=m.group(2)
 return s
def dump(p,sec):
 q=subprocess.run(['/usr/lib/llvm-22/bin/llvm-objcopy',f'--dump-section={sec}=/dev/stdout',str(p)],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
 return q.stdout if q.returncode==0 else None
def syms(p):
 s=cmd('nm','-P',str(p));return sorted(line.split(' ')[0] for line in s.splitlines() if line and not line.startswith('nm:'))
def undefs(p):return sorted(line.split(' ')[0] for line in cmd('nm','-u','-P',str(p)).splitlines() if line)
def modinfo(p):
 d={}
 for line in cmd('readelf','-p','.modinfo',str(p)).splitlines():
  m=re.search(r'\]\s+([^=\s]+)=(.*)$',line)
  if m:d.setdefault(m.group(1),[]).append(m.group(2))
 return d
results={}
for name,repro_path in paths.items():
 a=base/(name+'.ko');b=new/(name+'.nobtf.ko');sa=sections(a);sb=sections(b)
 common=sa.keys()&sb.keys();code=sorted(n for n in common if n.startswith(('.text','.init.text','.exit.text','.rodata','.data','.kcf','__kcfi')) and sa[n]=='PROGBITS')
 sect={n:{'ref':len(dump(a,n) or b''),'repro':len(dump(b,n) or b''),'same':dump(a,n)==dump(b,n)} for n in code}
 result={'section_inventory_same':set(sa)==set(sb),'missing_from_repro':sorted(set(sa)-set(sb)),'extra_in_repro':sorted(set(sb)-set(sa)),'code_sections':sect,'symbol_names_same':syms(a)==syms(b),'symbol_only_ref':sorted(set(syms(a))-set(syms(b)))[:30],'symbol_only_repro':sorted(set(syms(b))-set(syms(a)))[:30],'undefined_same':undefs(a)==undefs(b),'undefined_counts':[len(undefs(a)),len(undefs(b))],'modinfo_diff':{k:[modinfo(a).get(k),modinfo(b).get(k)] for k in set(modinfo(a))|set(modinfo(b)) if modinfo(a).get(k)!=modinfo(b).get(k)}}
 results[name]=result
 print(name,'section inventory',result['section_inventory_same'],'code same',sum(v['same'] for v in sect.values()),'/',len(sect),'symbols',result['symbol_names_same'],'undefined',result['undefined_same'],'modinfo diff',list(result['modinfo_diff']))
 print('different code sections',[(k,v['ref'],v['repro']) for k,v in sect.items() if not v['same']][:25])
 print('symbol differences',result['symbol_only_ref'][:5],result['symbol_only_repro'][:5])
Path('/work/tbx505x/analysis/module-audit-01/evidence/repro-structural.json').write_text(json.dumps(results,indent=2))
