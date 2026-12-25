#!/usr/bin/env python3
"""Read/verify preserved evidence and generate precise off-tablet datasets."""
import hashlib, json, pathlib, re, collections
base = pathlib.Path('outputs/native-stage-b-02')
out = pathlib.Path('outputs/clock-rcg-investigation-01')
checked = []
for line in (base/'evidence-manifest.sha256').read_text().splitlines():
    digest, name = line.split('  ', 1)
    p = base/name.removeprefix('./')
    data = p.read_bytes()
    assert hashlib.sha256(data).hexdigest() == digest, name
    checked.append({'path':name, 'bytes':len(data), 'sha256':digest})
archive = pathlib.Path('outputs/native-stage-b-02-evidence.tar.gz')
assert hashlib.sha256(archive.read_bytes()).hexdigest() == '0c7e13d13ab6b1262d2107fec018706c15f705848ef529400a841a198185b1ac'
(out/'evidence-read-audit.json').write_text(json.dumps({'checked_files':len(checked),'files':checked},indent=2)+'\n')
dm = base/'tablet-state/native-stage-b-02/post-msm-plus-3s/dmesg-full.txt'
lines = dm.read_text().splitlines()
events=[]
for i,s in enumerate(lines):
    if ('TBX505X_TRACE:' in s and not re.search(r'seq=([3-9]|\d{2,})\b', s)) or "rcg didn't update" in s or 'Failed to initialize panel' in s or '[drm] Initialized msm' in s:
        events.append({'dmesg_line':i+1,'raw':s,'ktime_ns':re.search(r'\bns=(\d+)',s)[1] if re.search(r'\bns=(\d+)',s) else None})
        # RCG call stacks provide the precise operation identity.
        if "rcg didn't update" in s:
            end=next((j for j in range(i+1,len(lines)) if 'end trace' in lines[j]),len(lines)-1)
            events[-1]['stack']=[x for x in lines[i:end+1] if re.search(r'update_config\+|clk_.*\+|opp.*\+|dsi_.*\+|msm_dsi.*\+',x)]
            if len([e for e in events if 'stack' in e]) == 2: break
# Continue through packet2 timeout without later warning stacks.
last=events[-1]['dmesg_line']
for i,s in enumerate(lines[last:],start=last):
    if 'seq=2 ' in s and 'TBX505X_TRACE:' in s or 'Failed to initialize panel' in s:
        if not any(e['raw']==s for e in events): events.append({'dmesg_line':i+1,'raw':s,'ktime_ns':re.search(r'\bns=(\d+)',s)[1] if re.search(r'\bns=(\d+)',s) else None})
(out/'packet1-packet2-events.json').write_text(json.dumps(events,indent=2)+'\n')
jl=(base/'kernel-continuous.log').read_text().splitlines()
warnings=[]
for i,s in enumerate(jl):
    if "rcg didn't update" not in s: continue
    end=next((j for j in range(i+1,len(jl)) if 'end trace' in jl[j]),len(jl)-1)
    block=jl[i:end+1]
    kind='BYTE_OPP' if any('_opp_config_clk_single' in x for x in block) else 'PIXEL_DIRECT'
    warnings.append({'line':i+1,'raw':s,'path':kind})
(out/'all-rcg-warnings.json').write_text(json.dumps(warnings,indent=2)+'\n')
# Read all raw log/state text. Deduplicate display only; keep full evidence untouched.
seen=set(); unique=[]
for s in jl:
    normalized=re.sub(r'^\[\s*[0-9.]+\] goon (kernel|unknown): ', '',s)
    if normalized not in seen:
        seen.add(normalized); unique.append(s)
(out/'continuous-unique-lines.txt').write_text('\n'.join(unique)+'\n')
print(f'EVIDENCE_FILES_VERIFIED={len(checked)}; RAW_CONTINUOUS_LINES={len(jl)}; UNIQUE_TEXT_LINES={len(unique)}')
print('RCG_PATH_COUNTS='+str(collections.Counter(w['path'] for w in warnings)))
for e in events:
    print(f"dmesg:{e['dmesg_line']} {e['raw']}")
    for s in e.get('stack',[]): print(s)
