"""Offline control trace extraction, no display or hardware operation."""
from pathlib import Path
import json,re,hashlib
root=Path.cwd();area=root/'outputs/display-freeze-01/cleanup-regression-01'
lines=(area/'control-kernel-live.txt').read_text().splitlines()
trace=[l for l in lines if 'TBX505X_TRACE:' in l]
packets=[]
for l in trace:
    if 'stage=packet_result' not in l:continue
    m=re.search(r'seq=(\d+).*?type=(0x[0-9a-f]+).*?success=(\d+).*?bytes=(.*?) ns=(\d+)',l)
    if m:packets.append({'seq':int(m[1]),'type':m[2],'success':int(m[3]),'payload':m[4].replace(' ',''),'ns':int(m[5]),'raw':l})
stock=json.loads((root/'outputs/clock-topology-investigation-02/stock-firmware/STOCK_ON_COMMANDS.json').read_text())
init=[];extra=[];pos=0
for p in packets:
    if pos<len(stock) and (p['type'],p['payload'])==(stock[pos]['type'],stock[pos]['payload']):
        init.append(p);pos+=1
    else:extra.append(p)
matches=pos==209
assert matches and all(p['success'] for p in init)
fifo=[];hs=[];underruns=[];pll=[];rcgs=[]
for l in trace:
    for field in ['fifo1','fifo2']:
        m=re.search(r'\b'+field+r'=([0-9a-f]+)',l)
        if m:fifo.append(int(m[1],16))
    for field in ['timeout1','timeout2']:
        m=re.search(r'\b'+field+r'=([0-9a-f]+)',l)
        if m:hs.append(int(m[1],16))
    m=re.search(r'\bunderruns=(\d+)',l)
    if m:underruns.append(int(m[1]))
    m=re.search(r'\bpll_stat=([0-9a-f]+)',l)
    if m:pll.append(int(m[1],16))
    if 'stage=video_control' in l:
        m=re.search(r'pixel_cmd=([0-9a-f]+).*?byte_cmd=([0-9a-f]+)',l)
        if m:rcgs.append([int(m[1],16),int(m[2],16)])
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
result={'classification':'CLEANUP_REGRESSION_CONFIRMED','boot_id':'<UUID>','trace_lines':len(trace),'panel_init_209_match':matches,'panel_init_successes':sum(p['success'] for p in init),'extra_transactions':extra,'packet_failures':[p for p in packets if not p['success']],'sampled_FIFO_overflow':any(x & 0x44440000 for x in fifo),'FIFO_samples':len(fifo),'HS_timeout_sampled':any(x & 1 for x in hs),'HS_samples':len(hs),'max_sampled_MDP_underruns':max(underruns) if underruns else None,'PLL_LOCK_all_video_controls':all(x&2 for x in pll) if pll else None,'PLL_control_samples':len(pll),'RCG_UPDATE_all_clear':all(not(a&1 or b&1) for a,b in rcgs) if rcgs else None,'fine_summary':[l for l in trace if 'stage=fine_summary' in l],'video_buffer':[l for l in trace if 'stage=video_buffer_begin' in l],'MSM_rc':0,'screen_observation':['brightness visibly lowered, smoother display','fully functional display and brightness, can turn off backlight as well'],'source_change':'NONE','build':'NONE','brightness_operations_injected':'NONE','actual_brightness_read':'NONE'}
with (area/'CONTROL_TRACE_ANALYSIS_FINAL.json').open('x') as f:json.dump(result,f,indent=2)
with (area/'CONTROL_TRACE_FINAL.txt').open('x') as f:f.write('\n'.join(trace)+'\n')
with (area/'CONTROL_PANEL_INIT_209.json').open('x') as f:json.dump(init,f,indent=2)
print(json.dumps(result,indent=2))
