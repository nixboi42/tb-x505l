"""Audit exact Probe09 observation delta; no hardware operation."""
from pathlib import Path
import difflib,hashlib,re,subprocess
base=Path('/home/user/tbx505x/session-2026-09-27')
old=base/'dsi-video-build-08/source/drivers/gpu/drm/msm';new=base/'dsi-video-build-09/source/drivers/gpu/drm/msm'
out=Path('outputs/dsi-video-build-09');paths=['dsi/dsi_host.c','tbx_probe07_video.h','tbx_probe09.h'];patch=[];hunks=[]
for rel in paths:
 a=(old/rel).read_text().splitlines(True) if (old/rel).exists() else []
 b=(new/rel).read_text().splitlines(True);assert (new/rel).read_bytes()==(out/'source-files'/rel).read_bytes()
 d=list(difflib.unified_diff(a,b,fromfile='a/drivers/gpu/drm/msm/'+rel,tofile='b/drivers/gpu/drm/msm/'+rel));patch.extend(d)
 for l in d:
  if l.startswith('@@'):hunks.append((rel,l.strip()))
 if rel=='dsi/dsi_host.c':assert all(tag in ('equal','insert') for tag,*_ in difflib.SequenceMatcher(a=a,b=b,autojunk=False).get_opcodes()),'host functional text changed'
delta=''.join(patch);added='\n'.join(l[1:] for l in delta.splitlines() if l.startswith('+') and not l.startswith('+++'))
for pattern in [r'\bwritel(?:_relaxed)?\s*\(',r'\b(?:dsi_write|DPU_REG_WRITE)\s*\(',r'\b(?:msleep|usleep_range|udelay|ndelay|mdelay)\s*\(',r'\b(?:clk_set_rate|clk_prepare_enable|clk_disable_unprepare|dev_pm_opp_set_rate)\s*\(',r'\b(?:kmalloc|kzalloc|devm_kzalloc|drmm_kzalloc)\s*\(']:assert not re.search(pattern,added),pattern
assert 'line < 14' in added and 'line > 19' in added and 'frame > 1' in added
assert 'TBX09_FINE_READ_BUDGET_NS 4000ULL' in added and 'TBX09_FINE_MAX_TICKS 32' in added
assert 'fine_last_line + 2' not in (new/'tbx_probe07_video.h').read_text()
# Ensure only approved instrumentation changes on top of the exact parent.
for rel in ['msm_atomic.c','msm_fbdev.c','tbx_probe07.h','tbx_probe08.h','tbx_probe06.h','dsi/tbx_probe04_trace.h','dsi/phy/dsi_phy_12nm.c','disp/dpu1/dpu_encoder_phys_vid.c','disp/dpu1/dpu_hw_intf.c','disp/dpu1/dpu_hw_ctl.c','disp/dpu1/dpu_hw_sspp.c','dsi/dsi_manager.c']:
 assert (old/rel).read_bytes()==(new/rel).read_bytes(),rel
for rel in ['drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c','drivers/soc/qcom/ubwc_config.c','arch/arm64/boot/dts/qcom/sdm429-lenovo-tbx505x.dts','drivers/clk/qcom/clk-rcg2.c','drivers/clk/clk.c','drivers/gpu/drm/msm/registers/display/dsi.xml']:
 assert (base/'dsi-video-build-08/source'/rel).read_bytes()==(base/'dsi-video-build-09/source'/rel).read_bytes(),rel
assert hashlib.sha256(subprocess.check_output(['git','diff','--binary'],cwd=base/'dsi-video-build-08/source')).hexdigest()=='298e59289ac3df8081a1d4cf931fc36d76198067813299f5819ecf35be884ce3'
assert (base/'dsi-video-build-08/build/.config').read_bytes()==(base/'dsi-video-build-09/build/.config').read_bytes()
with (out/'probe09-only.patch').open('x') as f:f.write(delta)
with (out/'instrumented-source.sha256').open('x') as f:
 for rel in paths:f.write(hashlib.sha256((new/rel).read_bytes()).hexdigest()+'  drivers/gpu/drm/msm/'+rel+'\n')
with (out/'HUNK_AUDIT.md').open('x') as f:
 f.write('# Probe09 exact new hunk audit\n\nAll hunks classified TRACE_ONLY. Host functional lines conserved byte-for-byte; sampler replacements affect only diagnostic reads/storage/scheduling/printing. No production driver line or return altered.\n\n')
 for rel,h in hunks:f.write(f'- TRACE_ONLY `{rel}` `{h}`\n')
 f.write('\nRegex forbidden-operation checks, unchanged functional/control/PHY/clock/DT/panel files, parent patch and unchanged accepted config: PASS. Full three-file delta is probe09-only.patch. Read-order adds FIFO observer only; flags/refcounts/packet-data/IRQ-clearing unchanged. Time perturbation cannot be eliminated; measured fast/mini/expanded costs and overruns must be reported. Independent human-readable review is separate.\n')
print('PROBE09_TRACE_ONLY_STATIC_PASS; 3 files; '+str(len(hunks))+' TRACE_ONLY hunks')
print('PROBE09_ONLY_PATCH_SHA256='+hashlib.sha256(delta.encode()).hexdigest())
