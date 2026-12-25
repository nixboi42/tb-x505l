from pathlib import Path
import hashlib,struct,json
out=Path('outputs/display-freeze-01/build');reports={}
for name in ['msm.ko','panel-inx-ili9881c-800p.ko','ubwc_config.ko']:
    b=(out/name).read_bytes();assert b[:6]==b'\x7fELF\x02\x01' and struct.unpack_from('<H',b,18)[0]==183
    shoff=struct.unpack_from('<Q',b,40)[0];ent,count,strings=struct.unpack_from('<HHH',b,58)
    hdr=[struct.unpack_from('<IIQQQQIIQQ',b,shoff+i*ent) for i in range(count)]
    st=b[hdr[strings][4]:hdr[strings][4]+hdr[strings][5]]
    cstr=lambda data,off:data[off:data.index(b'\0',off)].decode()
    sections={cstr(st,h[0]):h for h in hdr}
    assert sections['.gnu.linkonce.this_module'][5]==0x500,name
    assert '__versions' not in sections and '.BTF' not in sections and '.BTF.ext' not in sections,name
    # Modules with an init entry carry the live-kernel KCFI type word
    # immediately before init_module.  A data-only module may legitimately
    # have no init_module/.init.text at all (ubwc_config is such a module).
    mi=sections['.modinfo'];items=b[mi[4]:mi[4]+mi[5]].split(b'\0')
    vermagic=b'vermagic=7.1.3-msm89x7 SMP preempt mod_unload aarch64';assert vermagic in items
    if name=='msm.ko':assert b'depends=drm_exec,drm_gpuvm,gpu-sched,mdt_loader,ubwc_config,drm_display_helper' in items
    sym=sections['.symtab'];names=b[hdr[sym[6]][4]:hdr[sym[6]][4]+hdr[sym[6]][5]]
    ids=0;init_seen=False;init_ok=False
    for off in range(sym[4],sym[4]+sym[5],sym[9]):
        n,info,other,idx,val,size=struct.unpack_from('<IBBHQQ',b,off);n=cstr(names,n)
        ids+=n.startswith('__kcfi_typeid_')
        if n=='init_module':
            init_seen=True
            init_ok=idx==list(sections).index('.init.text') and val==4
    if init_seen:
        ini=sections['.init.text']
        assert init_ok and b[ini[4]:ini[4]+4]==bytes.fromhex('3530bb6f'),name
    # __kcfi_typeid_* symbols describe address-taken/indirect-call targets;
    # their absence is valid for simple modules.  MSM has them and must keep
    # them, while the successful Probe-12 panel/UBWC modules also have zero.
    if name=='msm.ko':assert ids>0,name
    assert b'TBX505X_TRACE:' not in b and b'tbx_probe' not in b,name
    reports[name]={'sha256':hashlib.sha256(b).hexdigest(),'size':len(b),'this_module':'0x500','vermagic':vermagic.decode().removeprefix('vermagic='),'KCFI_INIT':('0x6fbb3035' if init_seen else 'NO_INIT_ENTRY'),'KCFI_TYPEID_COUNT':ids,'KCFI_COMPATIBLE':True,'MODVERSIONS':False,'MODULE_BTF':False,'ELF':'AArch64 ELF64'}
assert hashlib.sha256((out/'CONFIG').read_bytes()).hexdigest()=='64728f20c2e3e8f2d8602f90147a3cf1d48c82e7b95efc5e2314796d346d8803'
dtb=out/'sdm429-lenovo-tbx505x.dtb';assert hashlib.sha256(dtb.read_bytes()).hexdigest()=='4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d','rebuilt DTB must exactly match reviewed'
reports['DTB']={'sha256':hashlib.sha256(dtb.read_bytes()).hexdigest(),'size':dtb.stat().st_size,'reviewed_byte_identical':True}
with (out/'ABI_IDENTITY.json').open('x') as f:json.dump(reports,f,indent=2)
print(json.dumps(reports,indent=2));print('CLEAN_ABI_GATE_PASS')
