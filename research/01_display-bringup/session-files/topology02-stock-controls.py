"""Bounded binary/data controls, read-only inputs, exclusive generated outputs."""
from pathlib import Path
import re,struct,json,hashlib,subprocess
base=Path.cwd();out=base/'outputs/clock-topology-investigation-02/stock-firmware'
stock=Path('/mnt/c/Users/user/Downloads/TB-X505L_USR_S001149_2210181723_Q00015_ROW/image')
source=Path('/home/user/tbx505x/session-2026-09-27/dsi-video-build-10/source')
def save(p,b):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('xb') as f:f.write(b)
def js(p,d):save(p,(json.dumps(d,indent=2)+'\n').encode())
panel=source/'drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c'
text=panel.read_text();on=text.split('static int inx_ili9881c_800p_on',1)[1].split('static int inx_ili9881c_800p_off',1)[0]
linux=[bytes(int(s.strip(),16) for s in m.split(',')) for m in re.findall(r'mipi_dsi_dcs_write_seq\(dsi, ([^;]+)\);',on)]
cmds=json.loads((out/'STOCK_ON_COMMANDS.json').read_text())
assert len(linux)==len(cmds)==209
assert all(a.hex()==b['payload'] and b['type']==('0x15' if len(a)==2 else '0x39') for a,b in zip(linux,cmds))
js(out/'COMMAND_COMPARISON.json',dict(linux_source=str(panel),linux_sha256=hashlib.sha256(panel.read_bytes()).hexdigest(),stock_count=len(cmds),linux_count=len(linux),payload_match=209,type_match=209,scope='init packet type/payload, not all reset/backlight lifecycle behavior'))
# DT panel settings excluding linkage phandles: all candidates identical.
panels=json.loads((out/'PANEL_CANDIDATES.json').read_text())
keys=sorted(set().union(*(p['properties'] for p in panels)))
vary={k for k in keys if any(p['properties'].get(k)!=panels[0]['properties'].get(k) for p in panels)}
js(out/'PANEL_VARIATION.json',dict(count=len(panels),varying_properties=sorted(vary),interpretation='Only phandle and optional supply-link differences; panel timing/mode/command bytes agree'))
# Scan stock binaries for exact panel-specific controls without assigning incidental numbers a clock meaning.
data=(stock/'emmc_appsboot.mbn').read_bytes();patterns={
 'stock_phy_timing8':bytes.fromhex('1b0b0c075090700b'),
 'panel_packet1_payload':bytes.fromhex('ff988103'),
 'on_command_full_mdss':(out/'STOCK_ON_COMMANDS.bin').read_bytes(),
 'horiz_u32_800_46_46_12':struct.pack('<4I',800,46,46,12),
 'horiz_u16_800_46_46_12':struct.pack('<4H',800,46,46,12),
 'pixel_71379000_le':struct.pack('<I',71379000),
 'pixel_71400000_le':struct.pack('<I',71400000),
 'lane_428274000_le':struct.pack('<I',428274000),
 'lane_428400000_le':struct.pack('<I',428400000),
 'vco_1713600000_le':struct.pack('<I',1713600000)}
hits={}
for name,pat in patterns.items():
 hits[name]=[m.start() for m in re.finditer(re.escape(pat),data)]
js(out/'BOOTLOADER_PATTERN_CONTROLS.json',dict(pattern_hits=hits,caution='Pattern presence alone does not establish pointer linkage, selected panel, runtime rate, or table ABI'))
# Preserve stock modules metadata and original raw lenovocust filesystem listing/config.
cust=stock/'lenovocust.img'
for cmd,label in [('stats','stats'),('ls -p /','root-list'),('ls -p /etc','etc-list')]:
 r=subprocess.run(['debugfs','-R',cmd,str(cust)],capture_output=True)
 save(out/'filesystem-images'/('lenovocust-'+label+'.txt'),r.stdout+r.stderr)
dest=out/'filesystem-extracted/lenovocust';dest.mkdir(parents=True,exist_ok=True)
for path,label in [('/etc','etc'),('/build.prop','build-prop')]:
 r=subprocess.run(['debugfs','-R',f'rdump {path} {dest}',str(cust)],capture_output=True)
 save(out/'filesystem-images'/('lenovocust-'+label+'-extract.txt'),r.stdout+r.stderr)
# Look for relevant textual properties across all original content with bounded contexts.
# Includes all sparse stored bytes; don't confuse unrelated network DSI configuration with display.
terms=[b'ili9881',b'panel-clockrate',b'bit-clock',b'bitclk',b'link-frequency',b'byte-clk',b'pixel-clk',b'dsi-clock',b'12nm']
scan=[]
for inv in json.loads((out/'INVENTORY.json').read_text()):
 p=stock/inv['path'];counts={t.decode():0 for t in terms};examples={t.decode():[] for t in terms};offset=0;tail=b''
 with p.open('rb') as f:
  while True:
   b=f.read(8*1024*1024)
   if not b:break
   joined=tail+b;lower=joined.lower();startoff=offset-len(tail)
   for term in terms:
    pos=0
    while True:
     pos=lower.find(term,pos)
     if pos<0:break
     if pos+len(term)>len(tail):
      counts[term.decode()]+=1
      if len(examples[term.decode()])<12:
       ctx=joined[max(0,pos-70):pos+len(term)+120]
       examples[term.decode()].append(dict(offset=startoff+pos,context=''.join(chr(x) if 32<=x<=126 else '.' for x in ctx)))
     pos+=len(term)
   tail=joined[-256:];offset+=len(b)
 scan.append(dict(path=inv['path'],counts=counts,examples=examples))
 if any(counts.values()):print('BINARY_TEXT_HITS',inv['path'],counts,flush=True)
js(out/'ALL_FILE_TERM_SCAN.json',scan)
print('CONTROLS_COMPLETE',flush=True)
