from pathlib import Path
import re,json
root=Path.cwd();raw=root/'outputs/display-freeze-01/failure-triage-01/raw'
rows=[];pattern=re.compile(r'^\[\s*(\d+\.\d+)\]\s*(.*)$')
text=(raw/'probe12-journal-kernel-only.txt').read_text()
for line in text.splitlines():
    m=pattern.match(line)
    if not m or 'Goodix-TS' in m[2]:continue
    t=float(m[1]);msg=m[2]
    if 525<=t<=541 and (not 'TBX505X_TRACE' in msg or re.search(r'stage=(?:power_|vcca_|pll_lock|video_sample|xfer |result |unprepare|host_disable|host_enable)',msg)):
        if 'stage=video_sample' in msg and not 'change=2' in msg:continue
        if 'stage=xfer' in msg and not ('tx_len=1 ' in msg or 'tx_len=3 ' in msg):continue
        if 'stage=result' in msg and not any('seq='+str(i)+' ' in msg for i in [210,211,212,213,214,215,216,426,427,428,429,639,640,641,642]):continue
        rows.append(line)
with (raw/'probe12-around-goodix-onset.txt').open('x') as f:f.write('\n'.join(rows)+'\n')
print('\n'.join(rows[:40]))
