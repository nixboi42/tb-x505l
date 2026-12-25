"""Offline parsing only; writes exclusive derived evidence, never tablet state."""
from pathlib import Path
import re, json, hashlib, collections
root=Path.cwd(); area=root/'outputs/display-freeze-01/failure-triage-01'; raw=area/'raw'
time_re=re.compile(r'^\[\s*(\d+\.\d+)\]\s*(.*)$')
err_re=re.compile(r'Goodix-TS.*Error (reading|writing) (\d+) bytes (?:from|to) (0x[0-9a-f]+): (-?\d+)')
def parse(path):
    errors={}; other=[]
    for line in path.read_text(errors='replace').splitlines():
        m=time_re.match(line)
        if not m: continue
        t,msg=m.groups(); e=err_re.search(msg)
        if e:
            operation,n,reg,errno=e.groups(); errors[(t,operation,n,reg,errno)]=msg
        elif not ('Goodix-TS' in msg and 'Error ' in msg): other.append((t,msg))
    return errors,other
def save(path,data):
    with path.open('x',encoding='utf-8',newline='\n') as f:f.write(data)
current,other=parse(raw/'current-boot-preservation.txt')
ordered=sorted(current,key=lambda x:float(x[0]))
save(raw/'all-current-goodix-errors.tsv','uptime\toperation\tbytes\tregister\terrno\tmessage\n'+''.join('\t'.join(k)+'\t'+current[k]+'\n' for k in ordered))
save(raw/'current-non-goodix-log.txt',''.join('['+t+'] '+msg+'\n' for t,msg in other))
hist=[]
for p in (root/'outputs').rglob('*'):
    if area in p.parents or not p.is_file() or p.suffix.lower() not in ('.txt','.log'):continue
    if p.stat().st_size>150_000_000:continue
    errors,_=parse(p)
    if not errors:continue
    keys=sorted(errors,key=lambda x:float(x[0]))
    hist.append({'path':p.relative_to(root).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'unique_error_count':len(keys),'first_uptime':keys[0][0],'first_message':errors[keys[0]],'last_uptime':keys[-1][0],'errno_counts':dict(collections.Counter(k[4] for k in keys))})
save(raw/'historical-goodix-index.json',json.dumps(hist,indent=2)+'\n')
probe12path=root/'outputs/display-freeze-01/validation/pre-clean-reboot-probe12/tablet-state-02-complete.txt'
prior,prior_other=parse(probe12path); pk=sorted(prior,key=lambda x:float(x[0]))
save(raw/'probe12-goodix-errors.tsv','uptime\toperation\tbytes\tregister\terrno\tmessage\n'+''.join('\t'.join(k)+'\t'+prior[k]+'\n' for k in pk))
save(raw/'probe12-non-goodix-log.txt',''.join('['+t+'] '+msg+'\n' for t,msg in prior_other))
summary={'current_unique_errors':len(ordered),'current_first':{'uptime':ordered[0][0],'message':current[ordered[0]]},'current_last_uptime':ordered[-1][0],'current_errno_counts':dict(collections.Counter(k[4] for k in ordered)),'probe12_first':{'uptime':pk[0][0],'message':prior[pk[0]]},'probe12_unique_errors':len(pk),'probe12_errno_counts':dict(collections.Counter(k[4] for k in pk)),'historical_files_with_errors':len(hist)}
save(raw/'analysis-metrics.json',json.dumps(summary,indent=2)+'\n'); print(json.dumps(summary,indent=2))
