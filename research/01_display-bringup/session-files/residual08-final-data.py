from pathlib import Path
import json,re,difflib,hashlib
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-08';j=json.loads((a/'binary-focused/BINARY_INDEX.json').read_text())
commands=json.loads((a/'COMPILE_COMMAND_CONTEXT.json').read_text())
for n in commands['working']:print(n,'normalized flags equal',commands['working'][n]['normalized_command']==commands['clean'][n]['normalized_command'])
on=json.loads((a.parent.parent/'clock-topology-investigation-02/stock-firmware/STOCK_ON_COMMANDS.json').read_text())
print('Stock waits:',[(x['ordinal'],x['payload'],x['wait_ms']) for x in on if x['wait_ms']])
print('Changed function instruction bytes:',[x['name'] for x in json.loads((a/'binary-focused/FUNCTION_DIFFERENCES.json').read_text()) if not x['relocation_masked_bytes_equal']])
for tag,x in j.items():
 print(tag,'text alignment',next(s['align'] for s in x['sections'] if s['name']=='.text'),'named probe symbols',[s['name'] for s in x['symbols'] if re.search(r'tbx0[4-9]|tbx1[012]',s['name'])])
raw=(a/'COMPLETE_WORKING_TO_CLEAN.diff').read_text();dead=''
for chunk in raw.split('--- working/'):
 n=chunk.splitlines()[0] if chunk else ''
 if '/tbx_probe' not in n:continue
 dead+='## '+n+'\n\nEvery line of this retained file is DEAD/UNREFERENCED in the current build: no active translation unit includes it, and no compiled dependency or symbol references it. All helper bodies, nested local variables, fields, counters, locks, timer/work structures and buffers below consequently have no initialization/read/write/acquisition/runtime layout in the module.\n\n```c\n'
 dead+='\n'.join(l[1:] for l in chunk.splitlines() if l.startswith('-') and not l.startswith('---'))+'\n```\n\n'
with (a/'DEAD_SUPPORT_COMPLETE.md').open('x') as f:f.write('# Exhaustive dormant support inventory\n\n'+dead)
for n in ['working','clean']:
 data=j[n]['functions'];print(n,'priority stack',[(fn,data[fn]['size']) for fn in ['dsi_host_irq','dsi_pll_12nm_init']])
