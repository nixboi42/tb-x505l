from pathlib import Path
import re,json,hashlib,sys
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-02'
lines=(a/'kernel-live.txt').read_text().splitlines()
trace=[l for l in lines if 'TBX505X_TRACE:' in l]
assert not any('stage=analog_on' in l or 'stage=stock_timing_pre_video' in l for l in trace)
packets=[]
for l in trace:
 m=re.search(r'seq=(\d+).*?stage=packet_result.*?type=(0x[0-9a-f]+).*?success=(\d+).*?bytes=(.*?) ns=(\d+)',l)
 if m:packets.append({'seq':int(m[1]),'type':m[2],'success':int(m[3]),'payload':m[4].replace(' ',''),'ns':int(m[5]),'raw':l})
stock=json.loads((a.parents[1]/'clock-topology-investigation-02/stock-firmware/STOCK_ON_COMMANDS.json').read_text())
init=[];extra=[];pos=0
for p in packets:
 if pos<len(stock) and (p['type'],p['payload'])==(stock[pos]['type'],stock[pos]['payload']):init.append(p);pos+=1
 else:extra.append(p)
def values(field):
 return [int(m[1],16) for l in trace for m in [re.search(r'\b'+field+r'=([0-9a-f]+)',l)] if m]
fifo=values('fifo1')+values('fifo2');hs=values('timeout1')+values('timeout2');pll=values('pll_stat')
underruns=[int(m[1]) for l in trace for m in [re.search(r'\bunderruns=(\d+)',l)] if m]
rcgs=[(int(m[1],16),int(m[2],16)) for l in trace if 'stage=video_control' in l for m in [re.search(r'pixel_cmd=([0-9a-f]+).*?byte_cmd=([0-9a-f]+)',l)] if m]
result={'fresh_boot_id':'<UUID>','trace_lines':len(trace),'init_commands_matched':pos,'init_successes':sum(p['success'] for p in init),'packet_failures':[p for p in packets if not p['success']],'extra_packets':extra,'sampled_FIFO_overflow':any(x&0x44440000 for x in fifo) if fifo else None,'FIFO_samples':len(fifo),'HS_timeout_sampled':any(x&1 for x in hs) if hs else None,'max_sampled_MDP_underruns':max(underruns) if underruns else None,'PLL_locked_video_samples':all(x&2 for x in pll) if pll else None,'PLL_samples':len(pll),'RCG_UPDATE_clear':all(not(x&1 or y&1) for x,y in rcgs) if rcgs else None,'RCG_samples':rcgs,'fine_summary':[l for l in trace if 'stage=fine_summary' in l],'PHY_interface_boundaries':[l for l in trace if any(s in l for s in ['stage=pll','stage=power_enable','where=host_enable','stage=interface','where=enable','stage=video_control'])]}
suffix=sys.argv[1] if len(sys.argv)>1 else ''
for name,data in [('TRACE_ANALYSIS'+suffix+'.json',json.dumps(result,indent=2)),('TRACE_ALL'+suffix+'.txt','\n'.join(trace)+'\n'),('PANEL_INIT_MATCHED'+suffix+'.json',json.dumps(init,indent=2))]:
 with (a/name).open('x') as f:f.write(data)
print(json.dumps({k:v for k,v in result.items() if k not in ['PHY_interface_boundaries','RCG_samples','extra_packets']},indent=2))
