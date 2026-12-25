"""Bounded ELF data-reference audit; no instruction disassembly or execution."""
from pathlib import Path
import struct,json,re
p=Path('/mnt/c/Users/user/Downloads/TB-X505L_USR_S001149_2210181723_Q00015_ROW/image/emmc_appsboot.mbn');b=p.read_bytes()
assert b[:6]==b'\x7fELF\x01\x01'
phoff=struct.unpack_from('<I',b,28)[0];phsize,phcount=struct.unpack_from('<HH',b,42)
segments=[]
for i in range(phcount):
 vals=struct.unpack_from('<8I',b,phoff+i*phsize)
 segments.append(dict(zip(['type','offset','vaddr','paddr','filesz','memsz','flags','align'],vals)))
def address(off):
 for s in segments:
  if s['type']==1 and s['offset']<=off<s['offset']+s['filesz']:return s['vaddr']+off-s['offset']
def offset(addr):
 for s in segments:
  if s['type']==1 and s['vaddr']<=addr<s['vaddr']+s['filesz']:return s['offset']+addr-s['vaddr']
refs=[]
for name in [b'inx_ili9881c_800p_video',b'qcom,mdss_dsi_inx_ili9881c_800p_video']:
 for m in re.finditer(re.escape(name+b'\0'),b):
  addr=address(m.start());entry=dict(name=name.decode(),string_offset=m.start(),vaddr=hex(addr) if addr is not None else None,references=[])
  if addr is not None:
   for r in re.finditer(re.escape(struct.pack('<I',addr)),b):
    lo=max(0,(r.start()//4-12)*4);hi=min(len(b),lo+160)
    words=struct.unpack('<'+str((hi-lo)//4)+'I',b[lo:hi])
    entry['references'].append(dict(offset=r.start(),context_start=lo,words_hex=[hex(w) for w in words],pointed_ascii=[b[o:o+60].split(b'\0')[0].decode('ascii',errors='replace') if (o:=offset(w)) is not None and all(32<=c<=126 for c in b[o:o+5]) else None for w in words]))
  refs.append(entry)
out=Path.cwd()/'outputs/clock-topology-investigation-02/stock-firmware/BOOTLOADER_ELF_DATA_REFERENCES.json'
with out.open('x') as f:json.dump(dict(segments=segments,panel_refs=refs,caution='Unidentified C struct layout; fields not promoted to clock/timing evidence without an ABI definition.'),f,indent=2)
print(json.dumps(dict(segments=segments,panel_refs=refs),indent=2))
