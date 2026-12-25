#!/usr/bin/env python3
import hashlib, pathlib, struct, subprocess, sys

f = pathlib.Path(sys.argv[1])
b = f.read_bytes()
digest = hashlib.sha256(b).hexdigest()
assert b[:6] == b'\x7fELF\x02\x01', 'ELF64 little-endian'
assert struct.unpack_from('<H', b, 18)[0] == 183, 'AArch64'
shoff = struct.unpack_from('<Q', b, 40)[0]
entsize, count, stridx = struct.unpack_from('<HHH', b, 58)
headers = [struct.unpack_from('<IIQQQQIIQQ', b, shoff+i*entsize) for i in range(count)]
strings = b[headers[stridx][4]:headers[stridx][4]+headers[stridx][5]]
def cstr(buf, off): return buf[off:buf.index(b'\0', off)].decode()
named = [(cstr(strings, h[0]), h) for h in headers]
sections = dict(named)
indices = {name: i for i, (name, _) in enumerate(named)}
assert sections['.gnu.linkonce.this_module'][5] == 0x500, 'this_module'
assert '__versions' not in sections, 'MODVERSIONS'
assert '.BTF' not in sections and '.BTF.ext' not in sections, 'deployment BTF state'
init = sections['.init.text']
assert b[init[4]:init[4]+4] == bytes.fromhex('3530bb6f'), 'KCFI init type'
sym = sections['.symtab']; st = headers[sym[6]]
names = b[st[4]:st[4]+st[5]]
kcfi = 0; init_ok = False
for off in range(sym[4], sym[4]+sym[5], sym[9]):
    name, info, other, idx, val, size = struct.unpack_from('<IBBHQQ', b, off)
    name = cstr(names, name)
    kcfi += name.startswith('__kcfi_typeid_')
    if name == 'init_module': init_ok = idx == indices['.init.text'] and val == 4
assert init_ok, 'init_module KCFI layout'
modinfo = sections['.modinfo']
items = b[modinfo[4]:modinfo[4]+modinfo[5]].split(b'\0')
vermagic = b'vermagic=7.1.3-msm89x7 SMP preempt mod_unload aarch64'
depends = b'depends=drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper'
assert vermagic in items, 'vermagic'
assert depends in items, 'dependency metadata'
assert subprocess.check_output(['sha256sum', '/home/user/tbx505x/session-2026-09-27/instrumentation-build-04/build/.config']).split()[0] == b'64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803'
print('MSM_SHA256=' + digest)
print('ELF=AArch64 ELF64; this_module=0x500')
print('vermagic=7.1.3-msm89x7 SMP preempt mod_unload aarch64')
print('KCFI_MODULE_INIT=0x6fbb3035; KCFI_TYPEID_COUNT=' + str(kcfi))
print('MODVERSIONS=disabled; MODULE_BTF=absent (accepted deployment state)')
print(depends.decode())
print('CONFIG_SHA256=64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803')
print('SOURCE_IDENTITY=RELATED_SOURCE; PROBE04_STATIC_ABI_PASS')
