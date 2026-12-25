"""Trace-only textual conservation checks plus exact accepted-source delta."""
from pathlib import Path
import difflib, hashlib, re

old = Path('/home/user/tbx505x/session-2026-09-27/scanout-build-06/source/drivers/gpu/drm/msm')
new = Path('/home/user/tbx505x/session-2026-09-27/dsi-video-build-07/source/drivers/gpu/drm/msm')
out = Path('outputs/dsi-video-build-07')
paths = ['msm_atomic.c', 'msm_fbdev.c', 'dsi/dsi_host.c', 'disp/dpu1/dpu_encoder_phys_vid.c', 'tbx_probe07.h', 'tbx_probe07_video.h']
patch = []
for rel in paths:
    a = (old/rel).read_text().splitlines(True) if (old/rel).exists() else []
    b = (new/rel).read_text().splitlines(True)
    patch.extend(difflib.unified_diff(a,b,fromfile='a/drivers/gpu/drm/msm/'+rel,tofile='b/drivers/gpu/drm/msm/'+rel))
    assert (new/rel).read_bytes() == (out/'source-files'/rel).read_bytes()
    # Existing behavioral lines may not be removed or changed.
    op = difflib.SequenceMatcher(a=a,b=b,autojunk=False)
    assert all(tag in ('equal','insert') for tag,*_ in op.get_opcodes()), rel
delta = ''.join(patch)
added = '\n'.join(l[1:] for l in delta.splitlines() if l.startswith('+') and not l.startswith('+++'))
for pattern in [r'\bwritel(?:_relaxed)?\s*\(', r'\b(?:dsi_write|DPU_REG_WRITE)\s*\(',
                r'\b(?:msleep|usleep_range|udelay|ndelay|mdelay)\s*\(',
                r'\b(?:clk_set_rate|clk_prepare_enable|clk_disable_unprepare|dev_pm_opp_set_rate)\s*\(',
                r'\b(?:kmalloc|kzalloc|devm_kzalloc|drmm_kzalloc)\s*\(']:
    assert not re.search(pattern, added), pattern
assert 'memcpy(data[valid++], map + off, 64)' in added
assert 'TBX07_MAX_RECORDS 96' in added and 'TBX07_MAX_TICKS 72' in added
(out/'probe07-only.patch').write_text(delta)
with (out/'instrumented-source.sha256').open('w') as f:
    for rel in paths:
        f.write(f'{hashlib.sha256((new/rel).read_bytes()).hexdigest()}  drivers/gpu/drm/msm/{rel}\n')
print('TRACE_ONLY_TEXTUAL_CONSERVATION_PASS: 6 files; existing lines unchanged; no added hardware writes/rates/sleeps/allocations')
print('PROBE07_ONLY_PATCH_SHA256='+hashlib.sha256(delta.encode()).hexdigest())
