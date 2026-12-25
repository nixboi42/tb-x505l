from pathlib import Path
import json,hashlib,re
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-08';j=json.loads((a/'binary-focused/BINARY_INDEX.json').read_text())
for tag in ['working','clean']:
 x=j[tag];secs={s['name']:s for s in x['sections']}
 print(tag,{n:secs.get(n,{}).get('size') for n in ['.text','.rodata','.data','.bss','.init.text','.gnu.linkonce.this_module']})
 for n in ['dsi_pll_12nm_init','dsi_host_irq','msm_dsi_host_power_on','msm_dsi_phy_enable']:
  print(tag,n,sorted(set(r['symbol'] for r in x['functions'][n]['relocations'] if r['symbol'])))
roots={'working':Path('/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-07/objects-subtract07'),'clean':Path('/home/user/tbx505x/session-2026-09-27/display-clean-build-01/objects/msm')}
result={}
for tag,root in roots.items():
 result[tag]={}
 for target in ['.dsi_host.o.cmd','.dsi_phy_12nm.o.cmd','.dpu_encoder_phys_vid.o.cmd']:
  p=next(root.rglob(target));s=p.read_text();line=s.splitlines()[0]
  normalized=re.sub(r'/home/user/tbx505x/session-2026-09-27/[^ ]+', '<PATH>',line)
  result[tag][target]={'path':str(p),'SHA256':hashlib.sha256(p.read_bytes()).hexdigest(),'command':line,'normalized_command':normalized}
with (a/'COMPILE_COMMAND_CONTEXT.json').open('x') as f:json.dump(result,f,indent=2)
print('Compile command context captured; no compiler invoked.')
