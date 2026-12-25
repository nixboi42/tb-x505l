#!/usr/bin/env python3
"""Generate derived evidence without modifying raw captures."""
import hashlib, json, re, shutil
from pathlib import Path
out = Path('outputs/native-stage-b-02')
lines = (out/'kernel-continuous.log').read_text().splitlines()
traces = [x for x in lines if 'TBX505X_TRACE:' in x]
assert len(traces) == 69
(out/'trace-all.txt').write_text('\n'.join(traces)+'\n')
indices = set()
for i, line in enumerate(lines):
    if 'TBX505X_TRACE:' in line: indices.update(range(max(0,i-5), min(len(lines),i+11)))
(out/'trace-context.txt').write_text('\n'.join(f'{i+1}: {lines[i]}' for i in sorted(indices))+'\n')
focus = re.compile(r'msm|mdss|mdp|dsi|panel|ili9881|dma|irq|CMD_DMA_DONE|timeout|clk|rcg|pll|phy|vcca|regulator|iommu|frame|vblank|simpledrm', re.I)
(out/'kernel-focus.txt').write_text('\n'.join(x for x in lines if focus.search(x))+'\n')
stats = {'trace_lines':len(traces),'rcg_update_warnings':sum("rcg didn't update its configuration" in x for x in lines),
         'xfer_ordinals':[int(re.search(r'seq=(\d+)',x)[1]) for x in traces if 'stage=xfer ' in x],
         'packet_timeout_ordinals':[int(re.search(r'seq=(\d+)',x)[1]) for x in traces if 'stage=packet_timeout ' in x],
         'irq_trace_lines':[x for x in traces if 'stage=irq ' in x],
         'kernel_continuous_sha256':hashlib.sha256((out/'kernel-continuous.log').read_bytes()).hexdigest(),
         'tablet_state_sha256':hashlib.sha256((out/'tablet-state.tar.gz').read_bytes()).hexdigest()}
(out/'analysis-stats.json').write_text(json.dumps(stats,indent=2)+'\n')
keys = ['stage=vcca_enable','stage=analog_on','stage=power_pm','stage=power_rate','vco=1713600000','stage=power_enable',
        'seq=1 stage=xfer ', 'seq=1 stage=post_kick','seq=1 stage=irq ', 'seq=2 stage=xfer ',
        'seq=2 stage=xfer_pm','seq=2 stage=xfer_rate','seq=2 stage=xfer_enable','seq=2 stage=pre_kick',
        'seq=2 stage=post_kick','seq=2 stage=timeout ', 'seq=2 stage=packet_timeout', 'seq=3 stage=packet_timeout']
selected = [next(x for x in traces if key in x) for key in keys]
(out/'trace-most-informative.txt').write_text('\n'.join(selected)+'\n')
assert stats['tablet_state_sha256'] == '16724693d85296e66ccc8d04dbea59e3d50803de4ea3e761c775637b58e1d290'
print(json.dumps(stats,indent=2))
