from pathlib import Path
import struct,hashlib,json,subprocess,re
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-09'
source=(Path.cwd()/'session-files/residual08-binary.py').read_text()
exec(source[source.index('def elf(p):'):source.index('\nall={}')])
w=a.parent/'cleanup-regression-07/msm.unstripped.ko';n=a/'msm.unstripped.ko'
wb,ws,wy,wr,wf=elf(w);nb,ns,ny,nr,nf=elf(n)
assert set(wf)==set(nf)
changed=[k for k in wf if wf[k]['normalized_SHA256']!=nf[k]['normalized_SHA256']]
assert changed==['dsi_host_irq'],changed
assert wf['dsi_host_irq']['size']==736 and nf['dsi_host_irq']['size']==712
layouts={}
for tag,p in [('working',w),('new',n)]:
 d=subprocess.check_output(['llvm-dwarfdump-22','--name=msm_dsi_host','--show-children',str(p)]).decode()
 with (a/(tag+'-host-members.txt')).open('x') as f:f.write(d)
 assert 'DW_AT_byte_size\t(0x0238)' in d
 fields={}
 for block in d.split('DW_TAG_member')[1:]:
  name=re.search(r'DW_AT_name\s+\("([^\"]+)"\)',block);v=re.search(r'DW_AT_data_member_location\s+\((0x[0-9a-f]+)\)',block)
  if name and v:fields[name[1]]=v[1]
 layouts[tag]=fields
 asm=subprocess.check_output(['llvm-objdump-22','-dr','--no-show-raw-insn','--disassemble-symbols=dsi_host_irq',str(p)]).decode()
 with (a/(tag+'-IRQ-disassembly.txt')).open('x') as f:f.write(asm)
 if tag=='new':assert not re.search(r'\[x19, #0x228\]',asm)
assert layouts['working']==layouts['new']
report={'result':'PASS','changed_instruction_bodies':changed,'IRQ_sizes':[736,712],'removed_counter_instructions':6,'host_size':'0x238','member_offsets_unchanged':layouts['new'],'other_function_bodies':'identical after relocation masking','MSM_SHA256':hashlib.sha256(nb).hexdigest()}
with (a/'BINARY_GATE.json').open('x') as f:json.dump(report,f,indent=2)
print(json.dumps(report,indent=2))
