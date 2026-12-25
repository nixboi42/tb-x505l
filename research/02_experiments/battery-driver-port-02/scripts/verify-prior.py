import pathlib,hashlib,json
R=pathlib.Path(__file__).resolve().parents[1];results=[]
for name in ['battery-bringup-01','battery-bringup-02','battery-driver-port-01']:
    p=R.parent/name;fail=[];count=0
    for line in (p/'FILE_SHA256SUMS').read_text().splitlines():
        expected,rel=line.split('  ',1);f=p/rel;count+=1
        if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()!=expected:fail.append(rel)
    results.append({'phase':name,'files':count,'changed_or_missing':fail,'pass':not fail})
assert all(x['pass'] for x in results),results
(R/'raw/prior-phase-integrity.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
