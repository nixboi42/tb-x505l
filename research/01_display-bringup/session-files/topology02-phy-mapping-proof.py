"""Verify only the checkpoint's PHY mapping; do not repeat the stock audit."""
from pathlib import Path
import json,struct,re,hashlib,subprocess
base=Path.cwd();out=base/'outputs/clock-topology-investigation-02';stock=out/'stock-firmware';ref=out/'reference-source'
source=Path('/home/user/tbx505x/session-2026-09-27/dsi-video-build-10/source')
def save(p,b):
 with p.open('xb') as f:f.write(b)
def js(p,d):save(p,(json.dumps(d,indent=2)+'\n').encode())
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def nodes(raw):
 _,total,pos,strpos,*_=struct.unpack_from('>10I',raw);stack=[];d={}
 while pos<total:
  tag=struct.unpack_from('>I',raw,pos)[0];pos+=4
  if tag==1:
   end=raw.index(0,pos);stack.append(raw[pos:end].decode());pos=(end+4)&~3;d['/'+'/'.join(stack[1:])]={}
  elif tag==2:stack.pop()
  elif tag==3:
   size,idx=struct.unpack_from('>II',raw,pos);pos+=8;end=raw.index(0,strpos+idx)
   d['/'+'/'.join(stack[1:])][raw[strpos+idx:end].decode()]=raw[pos:pos+size];pos=(pos+size+3)&~3
  elif tag==4:pass
  elif tag==9:break
  else:raise AssertionError(tag)
 return d
verified=[];expected=bytes.fromhex('1b0b0c070509070b')
for ent in json.loads((stock/'FDT_INDEX.json').read_text()):
 p=stock/ent['dtb'];raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==ent['sha256']
 for path,props in nodes(raw).items():
  if path.endswith('/qcom,mdss_dsi_inx_ili9881c_800p_video') and 'qcom,mdss-dsi-panel-name' in props:
   timing=props['qcom,mdss-dsi-panel-timings-phy-12nm'];assert timing==expected and len(timing)==8
   verified.append(dict(dtb=ent['dtb'],path=path,sha256=ent['sha256'],raw_timing_hex=timing.hex()))
assert len(verified)==63
example=verified[0]
check=subprocess.run(['fdtget','-t','bx',str(stock/example['dtb']),example['path'],'qcom,mdss-dsi-panel-timings-phy-12nm'],capture_output=True,text=True)
assert check.returncode==0 and bytes(int(v,16) for v in check.stdout.split())==expected
regs=[('HSTX_CLKLANE_HS0STATE_TIM_CTRL',0x188,0x80),('HSTX_CLKLANE_TRALSTATE_TIM_CTRL',0x18c,0x40),('HSTX_CLKLANE_CLKPOSTSTATE_TIM_CTRL',0x194,0x40),('HSTX_CLKLANE_REQSTATE_TIM_CTRL',0x180,0),('HSTX_DATALANE_HS0STATE_TIM_CTRL',0x1c8,0x80),('HSTX_DATALANE_TRAILSTATE_TIM_CTRL',0x1cc,0x40),('HSTX_DATALANE_REQSTATE_TIM_CTRL',0x1c0,0),('HSTX_DATALANE_EXITSTATE_TIM_CTRL',0x1d0,0xc0)]
current=source/'drivers/gpu/drm/msm/dsi/phy/dsi_phy_12nm.c';code=current.read_text()
enable=code.split('static int dsi_12nm_phy_enable',1)[1].split('static void dsi_12nm_phy_disable',1)[0]
reference_proofs=[]
for tag in ['','legacy-']:
 parser=ref/(tag+'mdss_dsi_panel.c');phy=ref/(tag+'mdss_dsi_phy_12nm.c');calc=ref/(tag+'mdss_dsi_phy.c')
 ptext=parser.read_text();rtext=phy.read_text();ctext=calc.read_text()
 assert re.search(r'phy_timing_12nm\[i\]\s*=\s*data\[i\]',ptext)
 assert re.search(r'timing_12nm\[i\]\s*=\s*pt->phy_timing_12nm\[i\]',ptext)
 assert 'len != 8' in ptext
 assert 'timing_12nm' not in ctext # Generic calculators never write this distinct array.
 assert not re.search(r'case\s+DSI_PHY_REV_12NM\s*:',ctext)
 checks=[]
 for idx,(reg,off,mask) in enumerate(regs):
  definition=re.search(r'#define\s+'+reg+r'\s+(0x[0-9a-fA-F]+)',rtext)
  assert definition and int(definition.group(1),16)==off
  match=re.search(r'DSI_PHY_W32\(ctrl->phy_io.base,\s*'+reg+r',\s*(.*?)\);',rtext,re.S)
  assert match and 'pd->timing_12nm['+str(idx)+']' in match.group(1)
  expr=match.group(1);bits=sum(1<<int(n) for n in re.findall(r'BIT\((\d+)\)',expr));assert bits==mask
  assert not re.search(r'<<|>>|\*|/|\+|-',expr.replace('pd->','pd.'))
  checks.append(dict(index=idx,register=reg,offset_hex=hex(off),or_mask_hex=hex(mask),expression=' '.join(expr.split())))
 reference_proofs.append(dict(version=tag or 'newer',files={str(p.relative_to(out)):digest(p) for p in [parser,phy,calc]},checks=checks,byte_parser=True,byte_copy=True,generic_calculator_writes_12nm=False))
mapped=[]
for idx,(reg,off,mask) in enumerate(regs):
 definition=re.search(r'#define\s+'+reg+r'\s+(0x[0-9a-fA-F]+)',code);assert definition and int(definition.group(1),16)==off
 m=re.search(r'writel\((0x[0-9a-fA-F]+)([^;]*?)\s*,\s*base\s*\+\s*'+reg+r'\s*\);',enable,re.S)
 assert m;raw=int(m.group(1),16);bits=sum(1<<int(n) for n in re.findall(r'BIT\((\d+)\)',m.group(2)));assert bits==mask
 mapped.append(dict(index=idx,register=reg,phy_offset_hex=hex(off),dsi0_phys_address_hex=hex(0x1a94400+off),stock_raw_hex=hex(expected[idx]),current_raw_hex=hex(raw),or_mask_hex=hex(mask),stock_mapped_register_hex=hex(expected[idx]|mask),current_register_hex=hex(raw|mask),different=raw!=expected[idx]))
assert [m['index'] for m in mapped if m['different']]==[4,5,6]
assert all(int(m['current_raw_hex'],16)==int(m['stock_raw_hex'],16)<<4 for m in mapped if m['different'])
js(stock/'PHY_MAPPING_PROOF.json',dict(result='CONCRETE_STOCK_VS_CURRENT_PHY_TIMING_CONFIG_BUG',source_sha256=digest(current),stock_expected=expected.hex(),candidates=verified,candidate_count=63,fdtget_output=check.stdout.strip(),reference_proofs=reference_proofs,mapping=mapped,nibble_shift_relationship='current_raw = stock_raw << 4 for indexes 4,5,6',historical_error_origin='UNKNOWN',stock_source_revision_identity='NOT_EXACT_PROVEN',runtime_causality='UNTESTED'))
patch=out/'UNAPPLIED-stock-phy-timings.patch'
before=digest(current);r=subprocess.run(['git','apply','--check',str(patch)],cwd=source,capture_output=True,text=True);assert r.returncode==0,(r.stdout,r.stderr)
assert digest(current)==before
diff=subprocess.run(['git','diff','--binary'],cwd=source,capture_output=True);diffhash=hashlib.sha256(diff.stdout).hexdigest()
assert diffhash=='cd17e65860ef45baf9b5e5cf2592aae1a24bb6bf6bac6106cb75f60ea925f6e2'
assert before=='dbf49b51c35fdf7e041744a1972f3a8ceae5f05edcab15b2e727c6045ec3b113'
js(out/'UNAPPLIED_PATCH_STATIC_CHECK.json',dict(check_only=True,applied=False,returncode=r.returncode,stdout=r.stdout,stderr=r.stderr,patch_sha256=digest(patch),accepted_phy_sha256=before,accepted_tracked_diff_sha256=diffhash,build=False,tablet_access=False))
print(json.dumps(dict(result='PHY_MAPPING_PASS',candidates=63,mismatched_indexes=[4,5,6],patch_check=r.returncode,source_unchanged=True),indent=2))
