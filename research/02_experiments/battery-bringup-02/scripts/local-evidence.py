import hashlib,json,pathlib,re,tarfile,zipfile
R=pathlib.Path(__file__).resolve().parents[1];P=R.parents[1]
(R/'raw').mkdir(exist_ok=True)
pattern=re.compile(r'TB[-_]?X505X|(?<![A-Za-z])X505X|product.*sku|qpnp-smb5|qpnp-qg|battery[-_,]data|batt(?:ery)?[-_,]id|Sunwoda|ATL_4850|PMI632',re.I)
inventory=[]; hits=[]; archives=[]
for root in [P/'outputs',P/'session-files',P/'work']:
    for f in root.rglob('*'):
        if not f.is_file() or R in f.parents or 'ssh-libs' in f.parts or '__pycache__' in f.parts:continue
        stat=f.stat();rel=f.relative_to(P).as_posix()
        inventory.append({'path':rel,'size':stat.st_size})
        if f.name.endswith(('.tar.gz','.tar.xz','.tgz')):
            with tarfile.open(f) as t:
                members=[]
                for m in t.getmembers():
                    if m.isfile():
                        members.append({'name':m.name,'size':m.size})
                        if m.size<2000000 and m.name.endswith(('.dts','.dtsi','.md','.json','.prop','.txt','.config')):
                            text=t.extractfile(m).read().decode('utf-8','replace')
                            for i,line in enumerate(text.splitlines(),1):
                                if pattern.search(line):hits.append({'path':rel+'!'+m.name,'line':i,'text':line[:1800]})
                archives.append({'path':rel,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'members':members})
        elif f.suffix=='.zip':
            with zipfile.ZipFile(f) as z:archives.append({'path':rel,'members':[{'name':i.filename,'size':i.file_size} for i in z.infolist()]})
        elif stat.st_size<10000000 and (f.suffix in ['.md','.txt','.json','.dts','.dtsi','.py','.sh','.prop','.config','.t'] or f.name=='KNOWN_GOOD_CONFIG'):
            text=f.read_text(encoding='utf-8',errors='replace')
            for i,line in enumerate(text.splitlines(),1):
                if pattern.search(line):hits.append({'path':rel,'line':i,'text':line[:1800]})
(R/'raw/local-file-inventory.json').write_text(json.dumps(inventory,indent=2),encoding='utf-8')
(R/'raw/local-content-matches.json').write_text(json.dumps(hits,indent=2),encoding='utf-8')
(R/'raw/local-archive-inventory.json').write_text(json.dumps(archives,indent=2),encoding='utf-8')
print(json.dumps({'files':len(inventory),'content_hits':len(hits),'archives':len(archives)},indent=2))
