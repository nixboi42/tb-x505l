#!/usr/bin/env python3
"""Actual deployed ELF and live-config inspection, not a static attestation."""
import hashlib, pathlib, struct, subprocess, gzip
root = pathlib.Path(__file__).resolve().parent.parent
pkg = root / 'package'
expected = '283bd8194f407cd1cd0f5d54e67b952ec98579f0af0907bd508fc993080ca268'
f = pkg / 'payload/modules/msm.ko'
b = f.read_bytes()
assert hashlib.sha256(b).hexdigest() == expected, 'MSM hash'
assert b[:6] == b'\x7fELF\x02\x01', 'ELF64 little-endian'
assert struct.unpack_from('<H', b, 18)[0] == 183, 'AArch64'
shoff = struct.unpack_from('<Q', b, 40)[0]
entsize, count, stridx = struct.unpack_from('<HHH', b, 58)
headers = [struct.unpack_from('<IIQQQQIIQQ', b, shoff+i*entsize) for i in range(count)]
strings = b[headers[stridx][4]:headers[stridx][4]+headers[stridx][5]]
def cstr(buf, off): return buf[off:buf.index(b'\0', off)].decode()
sections = {cstr(strings, h[0]): h for h in headers}
assert sections['.gnu.linkonce.this_module'][5] == 0x500, 'this_module'
assert '.BTF' not in sections and '.BTF.ext' not in sections, 'deployment BTF state'
assert '__versions' not in sections, 'MODVERSIONS'
init = sections['.init.text']
assert b[init[4]:init[4]+4] == bytes.fromhex('3530bb6f'), 'KCFI init type'
sym = sections['.symtab']
st = headers[sym[6]]
names = b[st[4]:st[4]+st[5]]
kcfi = 0
init_ok = False
for off in range(sym[4], sym[4]+sym[5], sym[9]):
    name, info, other, idx, val, size = struct.unpack_from('<IBBHQQ', b, off)
    name = cstr(names, name)
    kcfi += name.startswith('__kcfi_typeid_')
    if name == 'init_module': init_ok = idx == list(sections).index('.init.text') and val == 4
assert init_ok, 'init_module KCFI layout'
assert kcfi >= 241, 'KCFI symbol count'
modinfo = sections['.modinfo']
items = b[modinfo[4]:modinfo[4]+modinfo[5]].split(b'\0')
magic = b'vermagic=7.1.3-msm89x7 SMP preempt mod_unload aarch64'
assert magic in items, 'vermagic'
deps = b'depends=drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper'
assert deps in items, 'dependency metadata'
assert subprocess.check_output(['uname','-r']).strip() == b'7.1.3-msm89x7'
assert subprocess.check_output(['uname','-m']).strip() == b'aarch64'
config = gzip.decompress(pathlib.Path('/proc/config.gz').read_bytes()).decode()
assert hashlib.sha256(config.encode()).hexdigest() == '72c151f1bcb983224c604646719f313274e0b52b0be46196e5d666fe02d6e74e'
assert '# CONFIG_MODVERSIONS is not set' in config
assert 'CONFIG_CFI=y' in config and 'CONFIG_DEBUG_INFO_BTF_MODULES=y' in config
print('MSM_SHA256=' + expected)
print('ELF=AArch64 ELF64; this_module=0x500; vermagic=7.1.3-msm89x7 SMP preempt mod_unload aarch64')
print('KCFI_MODULE_INIT=0x6fbb3035; KCFI_TYPEID_COUNT=' + str(kcfi) + '; MODVERSIONS=disabled both sides')
print(deps.decode())
print('SOURCE_IDENTITY=RELATED_SOURCE; POST_PHY_SUBTRACT02_ABI_PASS')
