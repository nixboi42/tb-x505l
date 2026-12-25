import pathlib,re,json,hashlib
R=pathlib.Path(__file__).resolve().parents[1]
old=(R.parent/'battery-driver-port-01/source/stock/drivers/power/supply/qcom/pmic-voter.c').read_text()
new=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-a-src/drivers/power/supply/qcom-battery-common/voter.c').read_text()
def body(text,name):
    # Lexical extraction is only source-equivalence evidence, not linker closure.
    t=re.sub(r'/\*.*?\*/|//[^\n]*','',text,flags=re.S)
    m=re.search(r'\b'+name+r'\s*\([^;{}]*\)\s*\{',t);assert m,name
    start=m.end()-1;depth=0
    for i in range(start,len(t)):
        if t[i]=='{':depth+=1
        if t[i]=='}':
            depth-=1
            if not depth:return t[start:i+1]
def normalize(t):
    t=re.sub(r'\bqcom_(\w+)',r'\1',t)
    t=re.sub(r'\bQCOM_(VOTE_MIN|VOTE_MAX|VOTE_SET_ANY|NUM_VOTABLE_TYPES)',r'\1',t)
    return re.sub(r'\s+','',t)
names=['vote_min','vote_max','vote_set_any','get_client_str','is_client_vote_enabled_locked',
       'get_client_vote_locked','get_effective_result_locked','get_effective_client_locked','rerun_election','vote']
rows=[]
for name in names:
    a=body(old,name);b=body(new,name if name in ['vote_min','vote_max','vote_set_any','get_client_str'] else 'qcom_'+name)
    if name=='vote':a=a.replace('default:\n\t\treturn -EINVAL;','default:\n\t\trc = -EINVAL;\n\t\tgoto out;')
    a,b=normalize(a),normalize(b);assert a==b,name
    rows.append({'function':name,'normalized_sha256':hashlib.sha256(a.encode()).hexdigest(),'equivalent':True,
                 'allowed_change':'unlock on corrupt type default path' if name=='vote' else None})
(R/'raw/election-core-equivalence.json').write_text(json.dumps(rows,indent=2)+'\n')
print('PASS: 10 election/query/callback bodies match donor after API namespacing; one invalid-type unlock correction')
