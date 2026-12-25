#!/usr/bin/env python3
"""Pure arithmetic model of the inspected PLL/fixed-factor/byte2 providers.
Not a kernel execution or measurement; no tablet access.
"""
import json, pathlib
def quantize(vco):
    m=(max(1_000_000_000,min(2_000_000_000,vco))*4+19_200_000//2)//19_200_000
    m=max((1_000_000_000*4+19_200_000-1)//19_200_000,min(2_000_000_000*4//19_200_000,m))
    return 19_200_000*m//4
def byte_round(req):
    parent=quantize(req*32)//32
    hid=min((2*parent+req-1)//req-1,31)
    effective=parent*2//(hid+1) if hid else parent
    return {'request':req,'parent_rounded':parent,'hid':hid,'effective':effective,'vco':parent*32}
requested=byte_round(53_534_250)
assert requested['effective']==35_700_000 and requested['hid']==2
programmed=byte_round(requested['effective'])
assert programmed['vco']==1_142_400_000 and programmed['hid']==1
pixel_vco=quantize(71_379_000*24)
assert pixel_vco==1_713_600_000
result={'scope':'OFFLINE_SOURCE_MODEL_NOT_MEASURED_TRANSIENTS',
        'round_original_byte_request':requested,
        'program_OPP_rounded_byte_target':programmed,
        'byte_operation_predicted_pixel_parent':programmed['vco']//24,
        'pixel_restore_vco':pixel_vco,'pixel_after_restore':pixel_vco//24,
        'byte_after_pixel_restore':pixel_vco//32,
        'warning_dump_x22_values':[int('2d65180',16),int('4417a40',16)],
        'limitation':'x22 matches 47.6/71.4 MHz but variable binding in the exact live provider was not proven'}
pathlib.Path('outputs/clock-rcg-investigation-01/offline-rate-model.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
