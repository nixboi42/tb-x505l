from pathlib import Path
import re,json,sys
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-03'
lines=(a/'kernel-live.txt').read_text(encoding='utf-8').splitlines()
trace=[l for l in lines if 'TBX505X_TRACE:' in l]
for marker in ['stage=analog_on','stage=stock_timing_pre_video','stage=video_buffer_begin','stage=fine_summary','stage=fb_sample','stage=lm_ctl','stage=sspp']:
 assert not any(marker in l for l in trace),marker
packets=[]
for l in trace:
 m=re.search(r'seq=(\d+).*?stage=packet_result.*?type=(0x[0-9a-f]+).*?success=(\d+).*?bytes=(.*?) ns=(\d+)',l)
 if m:packets.append({'seq':int(m[1]),'type':m[2],'success':int(m[3]),'payload':m[4].replace(' ',''),'ns':int(m[5]),'raw':l})
stock=json.loads((a.parents[1]/'clock-topology-investigation-02/stock-firmware/STOCK_ON_COMMANDS.json').read_text())
init=[];extra=[];pos=0
for p in packets:
 if pos<len(stock) and (p['type'],p['payload'])==(stock[pos]['type'],stock[pos]['payload']):init.append(p);pos+=1
 else:extra.append(p)
def hexvals(field):
 return [int(m[1],16) for l in trace for m in [re.search(r'\b'+field+r'=(0x[0-9a-f]+|[0-9a-f]+)',l)] if m]
fifo=hexvals('fifo');timeout=hexvals('timeout');pupdate=hexvals('p_update');bupdate=hexvals('b_update')
locks=[int(m[1]) for l in trace for m in [re.search(r'\block=(\d+)',l)] if m]
rate=[l for l in trace if 'stage=power_rate' in l or 'stage=pll_lock' in l]
boot=re.search(r'FRESH_BOOT_ID=([^\s]+)',(a/'fresh-before-transfer.txt').read_text(encoding='utf-8')).group(1)
result={'fresh_boot_id':boot,'trace_lines':len(trace),'init_commands_matched':pos,'init_successes':sum(p['success'] for p in init),'packet_failures':[p for p in packets if not p['success']],'extra_packets':extra,'FIFO_observation_scope':'retained first-command/power host snapshots only; no early-video sampler','FIFO_values_count':len(fifo),'FIFO_overflow_in_retained_samples':any(x&0x44440000 for x in fifo) if fifo else None,'HS_timeout_in_retained_snapshots':any(x&1 for x in timeout) if timeout else None,'HS_timeout_early_video':'UNKNOWN (SET_A sampler removed)','MDP_underrun':'UNKNOWN (diagnostic snapshots removed); normal kernel warnings reviewed separately','interface_enable_timestamp':'UNKNOWN (SET_A removed)','frame_progression':'UNKNOWN (SET_A sampler removed)','PLL_lock_samples':len(locks),'PLL_locked_in_retained_samples':all(locks) if locks else None,'RCG_UPDATE_clear_in_retained_samples':not any(pupdate+bupdate) if pupdate and bupdate else None,'pixel_UPDATE_samples':len(pupdate),'byte_UPDATE_samples':len(bupdate),'rate_PLL_lines':rate}
suffix=sys.argv[1] if len(sys.argv)>1 else ''
for name,data in [('TRACE_ANALYSIS'+suffix+'.json',json.dumps(result,indent=2)),('TRACE_ALL'+suffix+'.txt','\n'.join(trace)+'\n'),('PANEL_INIT_MATCHED'+suffix+'.json',json.dumps(init,indent=2))]:
 with (a/name).open('x',encoding='utf-8') as f:f.write(data)
print(json.dumps({k:v for k,v in result.items() if k not in ['extra_packets','rate_PLL_lines']},indent=2))
