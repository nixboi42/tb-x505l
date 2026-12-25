"""Exact parent/delta audit for Probe-10; no tablet operation."""
from pathlib import Path
import difflib, hashlib, re, subprocess
base=Path('/home/user/tbx505x/session-2026-09-27')
old=base/'dsi-video-build-09/source'; new=base/'dsi-video-build-10/source'
out=Path('outputs/dsi-video-build-10'); prefix='drivers/gpu/drm/msm/'
paths=['dsi/dsi_host.c','tbx_probe07_video.h','tbx_probe09.h']
delta=[];hunks=[]
for rel in paths:
 a=(old/prefix/rel).read_text();b=(new/prefix/rel).read_text()
 assert (new/prefix/rel).read_bytes()==(out/'source-files'/rel).read_bytes()
 diff=list(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='a/'+prefix+rel,tofile='b/'+prefix+rel))
 delta.extend(diff);hunks += [(rel,l.strip()) for l in diff if l.startswith('@@')]
 if rel=='dsi/dsi_host.c':
  # Production host and every previous functional trace outside the replaced
  # diagnostic FIFO helper/new compact helper must remain byte-identical.
  marker='void msm_dsi_host_tbx09_fifo('
  end='void msm_dsi_host_tbx07_read('
  def conserved(s):
   lo=s.index('/* Probe09 Tier1:') if '/* Probe09 Tier1:' in s else s.index('/* Probe10 Tier1:')
   hi=s.rfind('/*',lo,s.index(end))
   # Leave the identical tbx07_read declaration/body and remaining host text.
   return s[:lo],s[s.index(end):]
  assert conserved(a)==conserved(b),'non-diagnostic host text changed'
text=''.join(delta)
added='\n'.join(l[1:] for l in text.splitlines() if l.startswith('+') and not l.startswith('+++'))
for pattern in [r'\bwritel(?:_relaxed)?\s*\(',r'\b(?:dsi_write|DPU_REG_WRITE)\s*\(',r'\b(?:msleep|usleep_range|udelay|ndelay|mdelay)\s*\(',r'\b(?:clk_set_rate|clk_prepare_enable|clk_disable_unprepare|dev_pm_opp_set_rate)\s*\(',r'\b(?:kmalloc|kzalloc|devm_kzalloc|drmm_kzalloc)\s*\(',r'\bwhile\s*\(']:
 assert not re.search(pattern,added),pattern
for rel in ['msm_atomic.c','msm_fbdev.c','tbx_probe07.h','tbx_probe08.h','tbx_probe06.h','dsi/tbx_probe04_trace.h','dsi/phy/dsi_phy_12nm.c','disp/dpu1/dpu_encoder_phys_vid.c','disp/dpu1/dpu_hw_intf.c','disp/dpu1/dpu_hw_ctl.c','disp/dpu1/dpu_hw_sspp.c','dsi/dsi_manager.c']:
 assert (old/prefix/rel).read_bytes()==(new/prefix/rel).read_bytes(),rel
for rel in ['drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c','drivers/soc/qcom/ubwc_config.c','arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts','drivers/clk/qcom/clk-rcg2.c','drivers/clk/clk.c','drivers/gpu/drm/msm/registers/display/dsi.xml']:
 assert (old/rel).read_bytes()==(new/rel).read_bytes(),rel
assert (base/'dsi-video-build-09/build/.config').read_bytes()==(base/'dsi-video-build-10/build/.config').read_bytes()
assert hashlib.sha256(subprocess.check_output(['git','diff','--binary'],cwd=old)).hexdigest()=='f896f39b9762d91913e1b52a3dd5dc7f3f0f105e8c18eb16353651fd92261d7b'
header=(new/prefix/'tbx_probe07_video.h').read_text()
assert 'line < 15' in header and 'line > 18' in header
assert 'TBX09_FINE_READ_BUDGET_NS 4000ULL' in header and 'TBX09_FINE_MAX_TICKS 32' in header
assert '&& !tbx07_video.first_overflow' in header
for name,content in [('probe10-only.patch',text),('instrumented-source.sha256',''.join(hashlib.sha256((new/prefix/r).read_bytes()).hexdigest()+'  '+prefix+r+'\n' for r in paths)),('HUNK_AUDIT.md','# Probe-10 exact hunk audit\n\n'+ '\n'.join('- TRACE_ONLY `'+r+'` `'+h+'`' for r,h in hunks)+'\n\nNo diagnostic writes, delays, allocators or loops added. Production host text conserved; functional PHY/clock/DT/panel/IRQ/control files unchanged.\n')]:
 with (out/name).open('x') as f:f.write(content)
print('PROBE10_TRACE_ONLY_STATIC_PASS; '+str(len(hunks))+' TRACE_ONLY hunks')
print('PROBE10_ONLY_PATCH_SHA256='+hashlib.sha256(text.encode()).hexdigest())
