#!/bin/sh
set -eu
[ "$(cat /proc/sys/kernel/random/boot_id)" = <UUID> ]
date -Iseconds
timeout 8 python3 - <<'PY'
import os, re, json, time, hashlib
from pathlib import Path
boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip()
assert boot=='<UUID>'
native=[(int(s.split()[0]),s.split(maxsplit=1)[1]) for s in Path('/proc/fb').read_text().splitlines() if s.split(maxsplit=1)[1]=='msmdrmfb']
assert len(native)==1, native
n,name=native[0]; sys=Path('/sys/class/graphics')/('fb'+str(n))
meta={p: (sys/p).read_text().strip() for p in ['name','virtual_size','bits_per_pixel','stride']}
assert meta['name']=='msmdrmfb' and meta['virtual_size']=='800,1280' and meta['bits_per_pixel']=='32' and meta['stride']=='3200', meta
drm=Path('/sys/kernel/debug/dri/1a01000.display-controller/state')
before=drm.read_text(); ids=re.findall(r'\bfb=(\d+)',before); active=[int(i) for i in ids if int(i)]
assert len(active)==1, active
inventory=Path('/sys/kernel/debug/dri/1a01000.display-controller/framebuffer').read_text()
assert 'framebuffer['+str(active[0])+']:' in inventory
print('DRM_STATE_BEFORE\n'+before+'\nFRAMEBUFFER_INVENTORY\n'+inventory,flush=True)
# Read-only fbdev sampling; no ioctl, mapping, pin, fence, cache operation or write.
positions=[(x,y) for y in [0,640,1279] for x in [0,400,784]]
positions += [(x,y) for y in [16,32,64,128,256] for x in [16,64,400]]
fd=os.open('/dev/fb'+str(n),os.O_RDONLY|os.O_CLOEXEC)
samples=[]; begin=time.monotonic_ns()
try:
    for x,y in positions:
        offset=y*3200+x*4; data=os.pread(fd,64,offset)
        assert len(data)==64
        samples.append({'x':x,'y':y,'offset':offset,'hex':data.hex(),'nonzero_bytes':sum(v!=0 for v in data),'nonblack_pixels':sum(any(data[i:i+3]) for i in range(0,64,4))})
finally: os.close(fd)
end=time.monotonic_ns(); after=drm.read_text()
after_active=[int(i) for i in re.findall(r'\bfb=(\d+)',after) if int(i)]
assert after_active==active, (active,after_active)
data=b''.join(bytes.fromhex(s['hex']) for s in samples); fnv=2166136261
for value in data:fnv=((fnv^value)*16777619)&0xffffffff
result={'boot_id':boot,'device':'/dev/fb'+str(n),'active_fb_id':active[0],'meta':meta,'begin_ns':begin,'end_ns':end,'windows':len(samples),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'fnv1a32':format(fnv,'08x'),'nonzero_bytes':sum(s['nonzero_bytes'] for s in samples),'nonblack_pixels':sum(s['nonblack_pixels'] for s in samples),'samples':samples,'scope':'bounded sampled windows only; not whole framebuffer; fbdev object attribution requires matching DRM inventory'}
print('READ_ONLY_FB_SAMPLE_JSON='+json.dumps(result,separators=(',',':')),flush=True)
print('DRM_STATE_AFTER\n'+after+'\nPROBE07_LATE_READ_ONLY_FB_SAMPLE_PASS',flush=True)
PY
