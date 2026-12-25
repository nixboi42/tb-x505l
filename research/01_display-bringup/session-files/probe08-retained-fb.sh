#!/bin/sh
set -eu
date -Iseconds
timeout 8 python3 - <<'PY'
import os,re,json,time,hashlib
from pathlib import Path
boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip()
assert boot==Path('/root/tbx505x-display-probe-08-native-07/state/native-stage-b-07/expected-boot-id').read_text().strip()
native=[(int(s.split()[0]),s.split(maxsplit=1)[1]) for s in Path('/proc/fb').read_text().splitlines() if s.split(maxsplit=1)[1]=='msmdrmfb']
assert len(native)==1,native
n,name=native[0];sys=Path('/sys/class/graphics')/('fb'+str(n))
meta={p:(sys/p).read_text().strip() for p in ['name','virtual_size','bits_per_pixel','stride']}
assert meta['name']=='msmdrmfb' and meta['virtual_size']=='800,1280' and meta['bits_per_pixel']=='32' and meta['stride']=='3200',meta
drm=Path('/sys/kernel/debug/dri/1a01000.display-controller/state')
invpath=drm.parent/'framebuffer'
before=drm.read_text();inventory=invpath.read_text()
active=[int(i) for i in re.findall(r'\bfb=(\d+)',before) if int(i)]
ids=[int(i) for i in re.findall(r'framebuffer\[(\d+)\]:',inventory)]
print('DRM_STATE_BEFORE\n'+before+'\nFRAMEBUFFER_INVENTORY\n'+inventory,flush=True)
assert len(ids)==1 and 'fbcon' in inventory,('ambiguous framebuffer',ids)
assert len(active)<=1 and (not active or active==ids),(active,ids)
assert re.search(r'size=800x1280',inventory) and re.search(r'pitch\[0\]=3200',inventory),inventory
positions=[(x,y) for y in [0,16,32,64,128,256,640,1279] for x in [0,16,64,160,320,400,640,784]]
fd=os.open('/dev/fb'+str(n),os.O_RDONLY|os.O_CLOEXEC);samples=[];begin=time.monotonic_ns()
try:
 for x,y in positions:
  offset=y*3200+x*4;data=os.pread(fd,64,offset);assert len(data)==64
  samples.append({'x':x,'y':y,'offset':offset,'hex':data.hex(),'nonzero_bytes':sum(v!=0 for v in data),'nonblack_pixels':sum(any(data[i:i+3]) for i in range(0,64,4))})
finally:os.close(fd)
end=time.monotonic_ns();after=drm.read_text();invafter=invpath.read_text()
assert [int(i) for i in re.findall(r'\bfb=(\d+)',after) if int(i)]==active
assert [int(i) for i in re.findall(r'framebuffer\[(\d+)\]:',invafter)]==ids
assert invafter==inventory,'inventory changed during read'
data=b''.join(bytes.fromhex(s['hex']) for s in samples)
result={'boot_id':boot,'device':'/dev/fb'+str(n),'retained_fb_id':ids[0],'active_scanout':bool(active),'meta':meta,'begin_ns':begin,'end_ns':end,'windows':len(samples),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'nonzero_bytes':sum(s['nonzero_bytes'] for s in samples),'nonblack_pixels':sum(s['nonblack_pixels'] for s in samples),'samples':samples,'scope':'Retained sole fbcon object; 64 distributed cachelines, 4096 bytes only; read-only; no wake/unblank; not proof of current UI, active scanout or whole-frame content'}
print('RETAINED_READ_ONLY_FB_JSON='+json.dumps(result,separators=(',',':')),flush=True)
print('DRM_STATE_AFTER\n'+after+'\nPROBE08_RETAINED_READ_ONLY_FB_PASS',flush=True)
PY
cat /sys/class/graphics/fb*/blank
cat /proc/modules
