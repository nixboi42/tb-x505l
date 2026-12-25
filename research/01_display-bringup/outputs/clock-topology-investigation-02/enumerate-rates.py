"""Offline, bounded enumeration of source-supported rate-plan arithmetic.
Generates analysis data only. No kernel build, source patch or tablet access.
Table rows are not panel-safe configurations or an emulation of CCF scheduling.
"""
import csv
import json
import math
from pathlib import Path

root = Path(__file__).resolve().parent
for name in ('RATE_COMBINATIONS.tsv', 'PIXEL_PLANS.tsv', 'GCC_HID_RATES.tsv', 'RATE_METRICS.json'):
    assert not (root / name).exists(), f'Refusing overwrite: {name}'
nominal_pixel = 71_379_000
baseline_pixel = 71_400_000
baseline_lane = 428_400_000
powers = (1, 2, 4, 8, 16, 32)
ratios = ((3, 8), (2, 9), (4, 9), (1, 1), (2, 3), (16, 35), (4, 15))
pixel_plans = []
rows = []
for multiplier in range(209, 417):
    vco = multiplier * 4_800_000
    for gp in powers:
        for divider in range(1, 9):
            parent = (vco // gp) // divider
            for n, d in ratios:
                requested_parent = nominal_pixel * d // n
                if abs(parent - requested_parent) > 100_000:
                    continue
                pixel = parent * n // d  # Existing pixel HID is bypass.
                pixel_plan = dict(vco_hz=vco, gp_div=gp, pixel_div=divider,
                    pixel_div_raw=divider-1, pixel_ratio=f'{n}/{d}',
                    pixel_parent_hz=parent, effective_pixel_hz=pixel,
                    parent_error_hz=parent-requested_parent,
                    pixel_error_vs_baseline_hz=pixel-baseline_pixel)
                pixel_plans.append(pixel_plan)
                for post in powers:
                    half_rate = vco // post
                    physical_lane = half_rate * 2
                    # Reference HSFREQRANGE lookup domain, NOT a panel maximum.
                    if not 80_000_000 <= physical_lane < 2_500_000_000:
                        continue
                    byte_parent = half_rate // 4
                    for hid in range(32):
                        byte = byte_parent if hid == 0 else byte_parent * 2 // (hid+1)
                        r = dict(pixel_plan, post_div=post,
                            byte_fixed_div=4, byte_parent_hz=byte_parent,
                            byte_hid_raw=hid,
                            effective_byte_hz=byte,
                            physical_lane_hz_from_pll=physical_lane,
                            eight_effective_byte_hz=byte*8,
                            lane_per_pixel=physical_lane/pixel,
                            serial_headroom_percent=(physical_lane/baseline_lane-1)*100,
                            byte_ingress_headroom_percent=(byte/53_550_000-1)*100,
                            byte_matches_phy_lane=(byte*8 == physical_lane),
                            exact_baseline_pixel=(pixel == baseline_pixel),
                            status='SOURCE_RATE_PLAN_NOT_PANEL_SAFE_OR_CCF_PROVEN')
                        rows.append(r)

def table(name, data):
    with (root/name).open('x', newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]),delimiter='\t')
        w.writeheader();w.writerows(data)

table('PIXEL_PLANS.tsv', pixel_plans)
table('RATE_COMBINATIONS.tsv', rows)
hid_rows=[]
# All discrete byte-parent rates in the pixel-compatible source plans.
for parent in sorted({r['byte_parent_hz'] for r in rows}):
    for hid in range(32):
        rate=parent if hid==0 else parent*2//(hid+1)
        hid_rows.append(dict(byte_parent_hz=parent,hid_raw=hid,
            divisor=1 if hid==0 else (hid+1)/2,effective_byte_hz=rate,
            no_mnd=True))
table('GCC_HID_RATES.tsv',hid_rows)
exact=[r for r in rows if r['exact_baseline_pixel'] and r['byte_matches_phy_lane'] and r['physical_lane_hz_from_pll'] > baseline_lane]
near=[r for r in rows if r['byte_matches_phy_lane'] and baseline_lane < r['physical_lane_hz_from_pll'] <= 500_000_000]
exact.sort(key=lambda r:(r['physical_lane_hz_from_pll'],abs(r['vco_hz']-1_713_600_000),r['gp_div'],r['pixel_div']))
near.sort(key=lambda r:(abs(r['effective_pixel_hz']-baseline_pixel),r['physical_lane_hz_from_pll']))
fixed_vco=[r for r in exact if r['vco_hz']==1_713_600_000 and r['gp_div']==4 and r['pixel_div']==6 and r['pixel_ratio']=='1/1']
metrics=dict(scope='OFFLINE_SOURCE_ENUMERATION_NOT_HARDWARE_SAFETY',
    pixel_tolerance='GCC parent tolerance 100000 Hz for nominal 71379000; no invented global +/-100k pixel tolerance',
    multiplier_count=208,pixel_plan_count=len(pixel_plans),rate_rows=len(rows),
    distinct_byte_parents=len({r['byte_parent_hz'] for r in rows}),hid_rows=len(hid_rows),
    exact_pixel_serial_increase_count=len(exact),exact_pixel_best=exact[:6],
    approximate_pixel_under_500_best=near[:6],
    same_vco_pixel_path_best=fixed_vco[:2],
    unquantized_reference_candidate=dict(vco_hz=1_999_200_000,post_div=8,gp_div=4,
        pixel_div=7,byte_hz=62_475_000,lane_hz=499_800_000,pixel_hz=71_400_000,
        status='SSC_FRACTIONAL_RATE_NOT_VALIDATED_ACCEPTED_QUANTIZER_REJECTS'),
    limitations=['Panel maximum unknown','CCF shared-parent coordination not modeled',
        'Reference lookup range not certified silicon rating',
        'No arbitrary GCC fractions or GP /3','Pixel HID remains bypass',
        '8*GCC-divided byte is NOT necessarily physical serial rate'])
assert pixel_plans and exact and fixed_vco
assert all(r['gp_div'] != 3 and r['byte_fixed_div']==4 for r in rows)
assert fixed_vco[0]['physical_lane_hz_from_pll']==856_800_000
with (root/'RATE_METRICS.json').open('x') as f:
    json.dump(metrics,f,indent=2);f.write('\n')
print(json.dumps(metrics,indent=2))
