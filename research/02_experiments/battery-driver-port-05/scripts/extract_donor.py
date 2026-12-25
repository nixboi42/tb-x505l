"""Extract unchanged C bodies, attach pinned hash/line receipt, compile only memory mocks."""
import pathlib,re,hashlib,json,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from audit import parse,R
selection={'smb5-lib.c':['smblib_set_charge_param','smblib_set_usb_suspend','smblib_set_icl_current','smblib_recover_from_soft_jeita'],
           'pmic-voter.c':['vote_min'],'battery.c':['get_fcc_split']}
parts=[];receipt=[]
for filename,names in selection.items():
    p=R/'raw/donor/qcom'/filename;s,_,fs,_=parse(p)
    for name in names:
        f=next(f for f in fs if f['name']==name)
        # A multiline signature starts on the line before its identifier in some definitions.
        begin=f['begin']
        if not re.match(r'(?:static\s+)?(?:int|void)',s[begin:f['body']]):
            begin=s.rfind('\n',0,begin-1)+1
        body=s[begin:f['end']]
        receipt.append(dict(file=str(p.relative_to(R)),function=name,start_line=s.count('\n',0,begin)+1,
                            source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                            excerpt_sha256=hashlib.sha256(body.encode()).hexdigest(),changes='NONE'))
        parts.append('/* Unchanged donor '+filename+':'+str(receipt[-1]['start_line'])+' */\n'+body)
(R/'tests/donor-excerpts.h').write_text('\n\n'.join(parts)+'\n')
(R/'tests/extraction-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
