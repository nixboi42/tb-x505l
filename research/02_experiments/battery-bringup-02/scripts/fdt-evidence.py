"""Extract validated flattened device trees; preserve every property as hex.
No overlay application, hardware access, or source-tree writes.
"""
import base64, hashlib, json, pathlib, re, struct, tarfile, zlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
STOCK = pathlib.Path(r'C:\Users\user\Downloads\TB-X505L_USR_S001149_2210181723_Q00015_ROW\image')
MAGIC = b'\xd0\x0d\xfe\xed'
def sha(b): return hashlib.sha256(b).hexdigest()
def strings(b):
    if b and b[0] >= 32 and b.endswith(b'\0') and b'\0\0' not in b and all(x in (0,9,10,13) or 32 <= x < 127 for x in b):
        return b.rstrip(b'\0').decode().split('\0')
    return None
def value(b):
    s = strings(b)
    if s is not None: return ', '.join(json.dumps(x) for x in s)
    if not b: return ''
    if len(b)%4 == 0: return '<'+' '.join('0x%x'%x for x in struct.unpack('>%dI'%(len(b)//4),b))+'>'
    return '['+b.hex(' ')+']'
def parse(b):
    h=struct.unpack_from('>10I',b)
    assert h[0]==0xd00dfeed and 40<=h[1]<=len(b) and 16<=h[5]<=17
    end=h[2]+h[9]; pos=h[2]; ss=b[h[3]:h[3]+h[8]]; stack=[]; nodes=[]
    assert end<=h[1] and h[3]+h[8]<=h[1]
    while pos < end:
        tok=struct.unpack_from('>I',b,pos)[0];pos+=4
        if tok==1:
            e=b.index(0,pos,end); name=b[pos:e].decode(); pos=(e+4)&~3
            path='/'+ '/'.join([n['name'] for n in stack[1:]]+[name]) if stack else '/'
            n={'name':name,'path':path,'properties':{},'children':[]}
            if stack: stack[-1]['children'].append(n)
            nodes.append(n);stack.append(n)
        elif tok==2: stack.pop()
        elif tok==3:
            size,noff=struct.unpack_from('>2I',b,pos);pos+=8
            key=ss[noff:ss.index(0,noff)].decode(); raw=b[pos:pos+size];pos=(pos+size+3)&~3
            stack[-1]['properties'][key]=raw
        elif tok==4: pass
        elif tok==9: assert not stack; return nodes
        else: raise ValueError('bad FDT token '+str(tok))
    raise ValueError('FDT end absent')
def flat(nodes):
    return [{ 'path':n['path'], 'properties':{k:{'hex':v.hex(),'value':value(v)} for k,v in n['properties'].items()} } for n in nodes]
def dts(nodes):
    lines=['/dts-v1/;','// Lossless property rendering; phandles retained numerically.']
    def walk(n,level):
        indent='\t'*level
        lines.append(indent+(n['name'] or '/')+' {')
        for k,b in n['properties'].items(): lines.append(indent+'\t'+k+(' = '+value(b) if b else '')+';')
        for c in n['children']: walk(c,level+1)
        lines.append(indent+'};')
    walk(nodes[0],0);return '\n'.join(lines)+'\n'
def save(b,dest):
    ns=parse(b);dest.parent.mkdir(parents=True,exist_ok=True)
    dest.with_suffix('.dtb').write_bytes(b)
    dest.with_suffix('.dts').write_text(dts(ns),encoding='utf-8')
    dest.with_suffix('.json').write_text(json.dumps(flat(ns),indent=2),encoding='utf-8')
    p=ns[0]['properties']
    keys=['model','compatible','qcom,msm-id','qcom,board-id','qcom,pmic-id','qcom,pmic-id-size','qcom,sku-id']
    power=[{'path':n['path'],'compatible':value(n['properties'].get('compatible',b'')), 'status':value(n['properties'].get('status',b''))} for n in ns if re.search(r'spmi|pmic|smb|charg|fuel|gauge|bms|battery|batt|vadc|iadc|adc_tm',n['path']+' '+str(strings(n['properties'].get('compatible',b''))),re.I)]
    return {'artifact':str(dest.relative_to(ROOT)), 'sha256':sha(b),'size':len(b),'identity':{k:value(p[k]) for k in keys if k in p}, 'power_nodes':power}
def main():
    live=(ROOT/'raw/00-live-baseline.txt').read_text(encoding='utf-8')
    fdt=base64.b64decode(live.split('LIVE_FDT_BASE64_BEGIN\n')[1].split('\nLIVE_FDT_BASE64_END')[0])
    result=[{'source':'live /sys/firmware/fdt',**save(fdt,ROOT/'current/live')}]
    config=live.split('LIVE_CONFIG_BEGIN\n')[1].split('\nLIVE_CONFIG_END')[0]
    (ROOT/'current/live.config').write_text(config,encoding='utf-8')
    dmesg=live.split('FULL_DMESG_BEGIN\n')[1].split('\nFULL_DMESG_END')[0]
    (ROOT/'raw/01-dmesg.txt').write_text(dmesg,encoding='utf-8')
    # Recover exact reviewed boot DTB from the existing immutable rollback archive.
    archive=ROOT.parent/'display-permanent-01/PRE_INSTALL.tar.gz'
    with tarfile.open(archive) as t:
        for m in t.getmembers():
            if m.isfile() and m.name.endswith('/sdm429-lenovo-tbx505x.dtb'):
                b=t.extractfile(m).read()
                result.append({'source':str(archive)+'!'+m.name,**save(b,ROOT/'current/reviewed-boot')})
                break
    inventory=[]
    for f in sorted(STOCK.iterdir()):
        if f.is_file(): inventory.append({'name':f.name,'size':f.stat().st_size})
    (ROOT/'stock').mkdir(exist_ok=True)
    (ROOT/'stock/file-inventory.json').write_text(json.dumps(inventory,indent=2))
    for name in ['build.prop','android-info.t','build_fingerprint.t','build_thumbprint.t','contents.x','partition.x']:
        f=STOCK/name
        if f.exists(): (ROOT/'stock'/name).write_bytes(f.read_bytes())
    hashes={}
    for name in ['boot.img','recovery.img','recovery-two-step.img','dtbo.img']:
        b=(STOCK/name).read_bytes(); hashes[name]=sha(b);start=0;i=0
        while True:
            offset=b.find(MAGIC,start)
            if offset<0: break
            start=offset+4
            try:
                size=struct.unpack_from('>I',b,offset+4)[0]
                if not 40<=size<=len(b)-offset: continue
                fdt=b[offset:offset+size];parse(fdt)
            except (ValueError,AssertionError,IndexError,UnicodeDecodeError,struct.error):continue
            dest=ROOT/'stock'/name.replace('.img','')/('candidate-%03d'%i)
            result.append({'source':name,'offset':offset,**save(fdt,dest)})
            i+=1;start=offset+size
        print(name,'validated FDTs',i)
        if name=='boot.img' and b.startswith(b'ANDROID!'):
            kernel_size=struct.unpack_from('<I',b,8)[0]; page=struct.unpack_from('<I',b,36)[0]
            kernel=b[page:page+kernel_size]
            (ROOT/'stock/boot-kernel.bin').write_bytes(kernel)
            if kernel.startswith(b'\x1f\x8b'):
                dec=zlib.decompressobj(16+zlib.MAX_WBITS)
                kernel=dec.decompress(kernel)+dec.flush()
                (ROOT/'stock/boot-kernel-decompressed.bin').write_bytes(kernel)
            textstrings=[s.decode('ascii','replace') for s in re.findall(rb'[\x20-\x7e]{6,}',kernel) if re.search(rb'qpnp|smbchg|smb1360|pmi8950|fuel.?gauge|bms|battery.?data|fg_mem|charger',s,re.I)]
            (ROOT/'stock/boot-kernel-power-strings.txt').write_text('\n'.join(textstrings),encoding='utf-8')
    (ROOT/'stock/source-sha256.json').write_text(json.dumps(hashes,indent=2))
    (ROOT/'dt-candidates.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print('total candidates',len(result))
    print(json.dumps([{'source':r['source'],'identity':r['identity'],'power_nodes':r['power_nodes']} for r in result[:3]],indent=2))
if __name__=='__main__':main()
