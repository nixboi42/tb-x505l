"""Offline Probe-06 arithmetic and evidence indexing; never contacts hardware."""
import hashlib
import json
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent.parent
EV = ROOT / 'outputs/native-stage-b-05'
inputs = [EV / n for n in ('kernel-live.log', 'TBX505X_TRACE-live-scanout.txt',
    'metrics-reviewed.json', 'SCREEN_OBSERVATION_PROBE06.md', 'final-preserve.txt')]
inputs += [ROOT / 'outputs/native-stage-b-05-evidence-reviewed.tar.gz',
           ROOT / 'outputs/scanout-build-06/probe06-only.patch',
           ROOT / 'outputs/scanout-build-06/disposable-full.patch']
def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for part in iter(lambda: f.read(1048576), b''):
            h.update(part)
    return h.hexdigest()

identities = {str(p.relative_to(ROOT)): sha(p) for p in inputs}
assert identities['outputs/native-stage-b-05-evidence-reviewed.tar.gz'] == 'bef45499491cbf735e64a4544b0665924c85d0f583acf28e89182d4e814de669'
receipt = OUT / 'INPUT_SHA256.json'
if receipt.exists():
    assert json.loads(receipt.read_text()) == identities, 'Preserved input changed'
else:
    receipt.write_text(json.dumps(identities, indent=2) + '\n', encoding='utf-8')

text = (EV / 'kernel-live.log').read_text(encoding='utf-8', errors='replace')
video = []
for lineno, line in enumerate(text.splitlines(), 1):
    if 'probe=06 stage=dsi_video' not in line:
        continue
    vals = dict(re.findall(r'(\w+)=(\S+)', line))
    vals.update(source_line=lineno)
    video.append(vals)
assert len(video) == 8
last_clean = max(int(v['ns']) for v in video if v['fifo'] == '11111000')
first_error = min(int(v['ns']) for v in video if v['fifo'] == '55551000')

pclk, byte, lanes = 71400000, 53550000, 4
ht, vt = 904, 1316
available = lanes * byte * ht / pclk
assert available == 2712
budget = {}
for name, wire in [('rgb_only', 2406), ('rgb_hss_eot', 2414),
                   ('aligned_rgb_hss_eot', 2416), ('extra_sync_and_three_empty_long_packets', 2444)]:
    budget[name] = {'required_aggregate_bytes': wire,
        'available_aggregate_bytes': available, 'spare_bytes': available-wire,
        'spare_percent_available': (available-wire)/available*100,
        'capacity_above_requirement_percent': (available/wire-1)*100,
        'remaining_transition_time_us': (available-wire)/(lanes*byte)*1e6}
rates = {'pll_quarter_multiplier': 0x25 | (0x5 << 6),
    'vco': 19200000*(0x25 | (0x5 << 6))/4,
    'pixel': pclk, 'byte': byte, 'lane_bits_per_second': byte*8,
    'aggregate_bits_per_second': lanes*byte*8,
    'pixel_rounding_percent': (pclk/71379000-1)*100,
    'byte_rounding_percent': (byte/53534250-1)*100,
    'ratio_byte_pixel': byte/pclk, 'line_drift_aggregate_bytes': lanes*byte*ht/pclk - ht*3,
    'frame_drift_aggregate_bytes': (lanes*byte*ht/pclk - ht*3)*vt,
    'refresh_nominal': 71379000/(ht*vt), 'refresh_programmed': pclk/(ht*vt),
    'line_us': ht/pclk*1e6, 'active_us': 800/pclk*1e6,
    'available_frame_aggregate_bytes': available*vt,
    'active_payload_frame_bytes': 800*1280*3}
result = {'video_snapshots': video,
    'last_clean_ns': last_clean, 'first_error_ns': first_error,
    'onset_window_us': (first_error-last_clean)/1000,
    'fifo_new_bits': [b for b in range(32) if (0x11111000 ^ 0x55551000) & (1 << b)],
    'rates': rates, 'line_budgets_conditional_not_wire_measurements': budget}
(OUT / 'CALCULATIONS.json').write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
(OUT / 'DECISIVE_TRACE_LINES.txt').write_text('\n'.join(line for line in text.splitlines()
    if 'probe=06 stage=dsi_video' in line or 'probe=06 stage=intf' in line) + '\n', encoding='utf-8')
print(json.dumps({'input_integrity':'PASS', 'rates':rates, 'budgets':budget,
                 'onset_window_us':result['onset_window_us']}, indent=2))
