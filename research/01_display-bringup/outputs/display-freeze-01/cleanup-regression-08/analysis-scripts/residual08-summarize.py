from pathlib import Path
import json,re,difflib,hashlib
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-08';b=a/'binary-focused'
j=json.loads((b/'BINARY_INDEX.json').read_text());w=j['working'];c=j['clean']
def sections(x):return {s['name']:s for s in x['sections']}
ws=sections(w);cs=sections(c)
rows=[(n,ws.get(n,{}).get('size',0),cs.get(n,{}).get('size',0)) for n in sorted(set(ws)|set(cs)) if ws.get(n,{}).get('size')!=cs.get(n,{}).get('size')]
def asm(p,functions):
 d={};key=None
 for l in p.read_text().splitlines():
  m=re.match(r'^[0-9a-f]+ <([^>]+)>:',l)
  if m:key=m[1];d[key]=[]
  elif key and re.match(r'^\s+[0-9a-f]+:',l):
   address=int(l.split(':',1)[0].strip(),16)
   symbol=functions.get(key)
   if not symbol or not symbol['value']<=address<symbol['value']+symbol['size']:continue
   s=l.split(':',1)[1].strip()
   if s.startswith('R_AARCH64'):continue
   s=re.sub(r'0x[0-9a-f]+ (?=<)','',s)
   d[key].append(s)
 return d
wa=asm(b/'working-disassembly.txt',w['functions']);ca=asm(b/'clean-disassembly.txt',c['functions'])
priority=['msm_dsi_host_init','msm_dsi_host_power_on','msm_dsi_host_enable','msm_dsi_host_xfer_prepare','msm_dsi_host_xfer_restore','dsi_link_clk_disable_6g','dsi_cmds2buf_tx','dsi_host_transfer','dsi_host_irq','msm_dsi_phy_enable','dsi_12nm_phy_enable','dsi_pll_12nm_init','dsi_pll_12nm_vco_prepare','dsi_pll_12nm_vco_set_rate','dpu_encoder_phys_vid_enable','dpu_hw_intf_enable_timing','dsi_link_clk_enable_6g']
text='# Focused generated instruction comparison\n\nAddresses of branch targets removed; function-relative labels retained. Relocation-masked byte results are independently preserved in BINARY_INDEX.json. Relocations are not silently equated.\n\n'
for n in priority:
 wf=w['functions'].get(n);cf=c['functions'].get(n)
 if not wf or not cf:continue
 text+='## '+n+'\n\nWorking/clean bytes '+str(wf['size'])+'/'+str(cf['size'])+'; instruction counts '+str(len(wa.get(n,[])))+'/'+str(len(ca.get(n,[])))+'; relocated-byte equality '+str(wf['normalized_SHA256']==cf['normalized_SHA256'])+'.\n\n'
 delta=''.join(difflib.unified_diff([x+'\n' for x in wa.get(n,[])],[x+'\n' for x in ca.get(n,[])],fromfile='working',tofile='clean',n=2))
 if delta:text+='```diff\n'+delta+'```\n\n'
with (a/'FUNCTION_CODEGEN_DIFFS_V2.md').open('x') as f:f.write(text)
def layout(tag):
 s=(a/(tag+'-host-members.txt')).read_text();d={}
 for block in s.split('DW_TAG_member')[1:]:
  n=re.search(r'DW_AT_name\s+\("([^\"]+)"\)',block);v=re.search(r'DW_AT_data_member_location\s+\((0x[0-9a-f]+)\)',block)
  if n and v:d[n[1]]=v[1]
 return d
wl=layout('working');cl=layout('clean');ld={n:{'working':wl.get(n),'clean':cl.get(n)} for n in sorted(set(wl)|set(cl)) if wl.get(n)!=cl.get(n)}
summary={'working_file_bytes':w['bytes'],'clean_file_bytes':c['bytes'],'section_size_differences':rows,'working_symbols':len(w['symbols']),'clean_symbols':len(c['symbols']),'working_relocations':w['relocation_count'],'clean_relocations':c['relocation_count'],'working_functions':len(w['functions']),'clean_functions':len(c['functions']),'host_member_differences':ld,'important_functions':{n:{'working':w['functions'].get(n),'clean':c['functions'].get(n)} for n in priority}}
with (a/'BINARY_SUMMARY_V2.json').open('x') as f:json.dump(summary,f,indent=2)
print(json.dumps({k:v for k,v in summary.items() if k!='important_functions'},indent=2))
