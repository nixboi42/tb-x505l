"""Canonical journal/tar and existing stock FDT analysis; offline only."""
from pathlib import Path
import re,json,struct,hashlib,tarfile,collections
root=Path.cwd();out=root/'outputs/display-freeze-01/failure-triage-01/raw'
time_re=re.compile(r'^\[\s*(\d+\.\d+)\]\s*(.*)$')
err_re=re.compile(r'Goodix-TS.*Error (reading|writing) (\d+) bytes (?:from|to) (0x[0-9a-f]+): (-?\d+)')
def save(name,data):
    with (out/name).open('x',encoding='utf-8',newline='\n') as f:f.write(data)
def errs(text):
    found=[]
    for line in text.splitlines():
        m=time_re.match(line)
        if m and (e:=err_re.search(m[2])):found.append((m[1],*e.groups(),m[2]))
    return found
metrics={}
for label,p,start,end in [('current',root/'outputs/display-freeze-01/failure-triage-01/raw/current-boot-preservation.txt','KERNEL_JOURNAL_BEGIN','KERNEL_JOURNAL_END'),('probe12',root/'outputs/display-freeze-01/validation/pre-clean-reboot-probe12/tablet-state-02-complete.txt','FULL_KERNEL_JOURNAL_BEGIN','FULL_KERNEL_JOURNAL_END')]:
    text=p.read_text(errors='replace').split(start,1)[1].split(end,1)[0];rows=errs(text)
    save(label+'-journal-goodix-errors.tsv','uptime\toperation\tbytes\tregister\terrno\tmessage\n'+''.join('\t'.join(r)+'\n' for r in rows))
    metrics[label]={'journal_error_records':len(rows),'first':rows[0],'last':rows[-1],'errno_counts':dict(collections.Counter(r[4] for r in rows))}
    save(label+'-journal-kernel-only.txt',text)
save('canonical-journal-metrics.json',json.dumps(metrics,indent=2)+'\n')
hist=[];searched=[]
for parent in [root/'outputs'/('native-stage-b-'+f'{i:02}') for i in range(4,10)]+[root/'outputs/native-probe12-stock-phy']:
    if not parent.exists():continue
    local=[];paths=[]
    for p in parent.rglob('*'):
        if not p.is_file():continue
        if p.suffix in ('.txt','.log'):
            rows=errs(p.read_text(errors='replace'));paths.append(p.relative_to(root).as_posix())
            if rows:local.append({'path':paths[-1],'count':len(rows),'first':rows[0],'last':rows[-1]})
        elif p.name in ('tablet-state.tar.gz','pre-reboot-current.tar.gz'):
            with tarfile.open(p,'r:gz') as tf:
                for member in tf:
                    if not member.isfile() or member.size>40_000_000:continue
                    if not re.search(r'(dmesg|journal|kernel|focus|interrupt|state)',member.name,re.I):continue
                    stream=tf.extractfile(member);text=stream.read().decode(errors='replace');rows=errs(text)
                    paths.append(p.relative_to(root).as_posix()+'::'+member.name)
                    if rows:local.append({'path':paths[-1],'count':len(rows),'first':rows[0],'last':rows[-1]})
    searched.append({'directory':parent.name,'searched_text_or_archive_members':len(paths),'files_with_goodix_errors':len(local)})
    hist+=local
save('historical-archive-goodix-hits.json',json.dumps(hist,indent=2)+'\n');save('historical-search-coverage.json',json.dumps(searched,indent=2)+'\n')
def parse(raw):
    _,total,off,strings,*_=struct.unpack_from('>10I',raw);pos=off;stack=[];nodes={}
    while pos<total:
        token=struct.unpack_from('>I',raw,pos)[0];pos+=4
        if token==1:
            end=raw.index(0,pos);stack.append(raw[pos:end].decode());pos=(end+4)&~3;nodes['/'+'/'.join(stack[1:])]={}
        elif token==2:stack.pop()
        elif token==3:
            size,idx=struct.unpack_from('>II',raw,pos);pos+=8;end=raw.index(0,strings+idx);name=raw[strings+idx:end].decode();nodes['/'+'/'.join(stack[1:])][name]=raw[pos:pos+size];pos=(pos+size+3)&~3
        elif token==4:pass
        elif token==9:break
        else:raise ValueError(token)
    return nodes
def rep(v):
    if not v:return True
    if v[-1:]==b'\0' and all(c==0 or 32<=c<=126 for c in v):return {'strings':v[:-1].decode().split('\0')}
    obj={'hex':v.hex()}
    if len(v)%4==0:obj['cells']=list(struct.unpack('>'+str(len(v)//4)+'I',v))
    return obj
stock=root/'outputs/clock-topology-investigation-02/stock-firmware';records=[];bases=[]
for ent in json.loads((stock/'FDT_INDEX.json').read_text()):
    p=stock/ent['dtb'];nodes=parse(p.read_bytes());touch={k:v for k,v in nodes.items() if 'goodix' in str(v.get('compatible',b''))}
    if touch:
        interesting={k:v for k,v in nodes.items() if k in touch or k=='/' or k.endswith('/__fixups__') or any(w in k for w in ['goodix','gt9','touch','dsi_inx','supply'])}
        records.append({'dtb':ent['dtb'],'sha256':ent['sha256'],'nodes':{k:{n:rep(v) for n,v in props.items()} for k,props in interesting.items()}})
    if ent['dtb'].startswith('dt/boot-img-fdt-001-'):
        interesting={k:v for k,v in nodes.items() if k=='/' or k.endswith('/__symbols__') or '78b7000' in k or 'dsi_ctrl' in k or 'dsi_phy' in k or 'dsi_inx' in k or 'ts_int' in k or 'ts_reset' in k}
        bases.append({'dtb':ent['dtb'],'sha256':ent['sha256'],'nodes':{k:{n:rep(v) for n,v in props.items()} for k,props in interesting.items()}})
save('stock-touch-resource-candidates.json',json.dumps(records,indent=2)+'\n');save('stock-base-resource-links.json',json.dumps(bases,indent=2)+'\n')
print(json.dumps({'canonical_metrics':metrics,'historical_coverage':searched,'stock_goodix_candidates':len(records)},indent=2))
