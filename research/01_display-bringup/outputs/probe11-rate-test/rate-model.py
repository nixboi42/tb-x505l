"""Offline arithmetic check of the current accepted provider, no file writes.
Not a hardware measurement, PLL capability validation, or clock-tree patch.
"""
from fractions import Fraction
import json

pixel = 71_400_000
fractions = [(3, 8), (2, 9), (4, 9), (1, 1), (2, 3), (16, 35), (4, 15)]
vcos = [4_800_000 * m for m in range(209, 417)]
assert min(vcos) >= 1_000_000_000 and max(vcos) <= 2_000_000_000
matches = []
for vco in vcos:
    for n, d in fractions:
        # GCC HID register zero and one both represent undivided output;
        # subsequent values divide by (hid+1)/2. These can never boost rate.
        for hid in range(32):
            rate = Fraction(vco, 24) * Fraction(n, d)
            if hid:
                rate *= Fraction(2, hid + 1)
            if rate == pixel:
                matches.append(dict(vco=vco, ratio=f"{n}/{d}", hid=hid))
assert {r['vco'] for r in matches} == {1_713_600_000}
assert all(r['ratio'] == '1/1' for r in matches)
assert max(vcos) == 1_996_800_000
assert Fraction(pixel * 28) == 1_999_200_000 > max(vcos)
margin = Fraction(2400, 2408) - 1
result = {
    'scope': 'OFFLINE_CURRENT_PROVIDER_MODEL_NOT_HARDWARE',
    'matching_pixel_71400000_configurations': matches,
    'fraction_required_vco_hz': [
        dict(ratio=f'{n}/{d}', vco=float(Fraction(pixel * 24 * d, n)))
        for n, d in fractions],
    'vco_representable_min_max_hz': [min(vcos), max(vcos)],
    'baseline_hz': dict(vco=1_713_600_000, byte=53_550_000,
                        lane=428_400_000, pixel=71_400_000),
    'rejected_shared_step_hz': dict(vco=1_718_400_000, byte=53_700_000,
                                   lane=429_600_000, pixel=71_600_000),
    'conditional_margin_percent_both': float(margin * 100),
    'decision': 'STOP_CURRENT_CLOCK_ARCHITECTURE',
}
print(json.dumps(result, indent=2))
