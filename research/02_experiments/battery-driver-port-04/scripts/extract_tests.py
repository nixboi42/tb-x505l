import hashlib,json,pathlib,re
R=pathlib.Path(__file__).resolve().parents[1]
names={'smb5-lib.c':['smblib_set_charge_param','smblib_set_prop_system_temp_level'],
       'qpnp-smb5.c':['thermal_fb_notifier_resume_work','thermal_notifier_callback'],
       'fbmem.c':['fb_blank']}
parts=[]; receipt=[]
for file,funcs in names.items():
    p=R/'raw/donor'/file; s=p.read_text()
    for fun in funcs:
        m=re.search(r'^(?:static )?(?:int|void)\s*\n?'+fun+r'\s*\(',s,re.M)
        assert m,fun
        start=m.start(); b=s.index('{',m.end()); end=b+1; depth=1
        while depth:
            depth+=(s[end]=='{')-(s[end]=='}');end+=1
        body=s[start:end]
        parts.append('/* Exact donor excerpt: '+file+':'+str(s.count('\n',0,start)+1)+' */\n'+body)
        receipt.append(dict(source=file,function=fun,start_line=s.count('\n',0,start)+1,end_line=s.count('\n',0,end)+1,
                            source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),excerpt_sha256=hashlib.sha256(body.encode()).hexdigest(),changes='none'))
(R/'tests/donor-excerpts.h').write_text('\n\n'.join(parts)+'\n')
(R/'tests/extraction-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('Extracted 5 byte-exact function bodies for memory-only contract tests')
