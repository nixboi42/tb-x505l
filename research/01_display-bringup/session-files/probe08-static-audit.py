"""Exact TRACE_ONLY delta; only old diagnostic sampler may be replaced."""
from pathlib import Path
import difflib,hashlib,re,subprocess
base=Path('/home/user/tbx505x/session-2026-09-27')
old=base/'dsi-video-build-07/source/drivers/gpu/drm/msm'
new=base/'dsi-video-build-08/source/drivers/gpu/drm/msm'
out=Path('outputs/dsi-video-build-08')
paths=['dsi/dsi_host.c','tbx_probe07_video.h','tbx_probe08.h'];patch=[]
for rel in paths:
 a=(old/rel).read_text().splitlines(True) if (old/rel).exists() else []
 b=(new/rel).read_text().splitlines(True)
 assert (new/rel).read_bytes()==(out/'source-files'/rel).read_bytes()
 patch.extend(difflib.unified_diff(a,b,fromfile='a/drivers/gpu/drm/msm/'+rel,tofile='b/drivers/gpu/drm/msm/'+rel))
 if rel=='dsi/dsi_host.c':
  assert all(tag in ('equal','insert') for tag,*_ in difflib.SequenceMatcher(a=a,b=b,autojunk=False).get_opcodes())
delta=''.join(patch); added='\n'.join(l[1:] for l in delta.splitlines() if l.startswith('+') and not l.startswith('+++'))
for pattern in [r'\bwritel(?:_relaxed)?\s*\(',r'\b(?:dsi_write|DPU_REG_WRITE)\s*\(',r'\b(?:msleep|usleep_range|udelay|ndelay|mdelay)\s*\(',r'\b(?:clk_set_rate|clk_prepare_enable|clk_disable_unprepare|dev_pm_opp_set_rate)\s*\(',r'\b(?:kmalloc|kzalloc|devm_kzalloc|drmm_kzalloc)\s*\(']:assert not re.search(pattern,added),pattern
assert 'line < 10' in added and 'line > 55' in added and 'fine_last_line + 2' in added
assert 'TBX08_FINE_READ_BUDGET_NS 8000ULL' in added and 'TBX08_FINE_MAX_TICKS 40' in added
assert 'frame != tbx07_video.first_frame' in added
# All other source bytes must match accepted parent, including untracked PHY/headers.
for rel in ['msm_atomic.c','msm_fbdev.c','tbx_probe07.h','tbx_probe06.h','dsi/tbx_probe04_trace.h','dsi/phy/dsi_phy_12nm.c','disp/dpu1/dpu_encoder_phys_vid.c']:
 assert (old/rel).read_bytes()==(new/rel).read_bytes(),rel
for p in ['drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c','drivers/soc/qcom/ubwc_config.c','arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts']:
 assert (base/'dsi-video-build-07/source'/p).read_bytes()==(base/'dsi-video-build-08/source'/p).read_bytes(),p
assert hashlib.sha256(subprocess.check_output(['git','diff','--binary'],cwd=base/'dsi-video-build-07/source')).hexdigest()=='0a9de03c10af172f43f7a73dbb3fa132032214404fbd35dbae086a7a1d45ad3c'
(out/'probe08-only.patch').write_text(delta)
with (out/'instrumented-source.sha256').open('w') as f:
 for rel in paths:f.write(hashlib.sha256((new/rel).read_bytes()).hexdigest()+'  drivers/gpu/drm/msm/'+rel+'\n')
print('PROBE08_TRACE_ONLY_STATIC_PASS: 3 files; host functional lines conserved; replaced old diagnostic sampling only; no hardware writes, rates, sleeps, allocation')
print('PROBE08_ONLY_PATCH_SHA256='+hashlib.sha256(delta.encode()).hexdigest())
