"""Offline conditional phase bounds; no fabricated physical HS activity."""
from pathlib import Path
import re,json,statistics
run=Path('outputs/native-stage-b-09')
raw=(run/'kernel-live.log').read_text(errors='replace').splitlines()
def fields(line):return dict(re.findall(r'(\w+)=([^\s]+)',line))
rows=[fields(l) for l in raw if 'probe=10 stage=horizontal_observation ' in l]
rows=[r for r in rows if r.get('valid')=='1' and r.get('frame')=='1']
period=904/71.4*1000 # ns, NOMINAL CCF constant-rate model
reads=[]
for r in rows:
 for label,key,a,b in [('before','line','line_begin_ns','line_read_ns'),('after','line_end','line_end_begin_ns','line_end_read_ns')]:
  reads.append({'order':int(r['order']),'which':label,'line':int(r[key]),'a_ns':int(r[a]),'b_ns':int(r[b])})
# If a line read returns L at some instant in [a,b], then its start is
# <=b and its end>a. Transform those inequalities to line15 origin.
# Neither this hardware's counter update phase nor SSC is proven; conditional.
lo=max((r['a_ns']-(r['line']-15+1)*period for r in reads),default=None)
hi=min((r['b_ns']-(r['line']-15)*period for r in reads),default=None)
valid=lo is not None and lo<=hi
phase=[]
for r in rows:
 f0=int(r['fifo_begin_ns']);f1=int(r['fifo_end_ns'])
 if valid:
  # Account for line rollover across the FIFO sandwich by listing both lines.
  for line in range(int(r['line']),int(r['line_end'])+1):
   origin0=lo+(line-15)*period;origin1=hi+(line-15)*period
   a=max(0,f0-origin1);b=min(period,f1-origin0)
   if a>b:continue
   px0=a*71.4/1000;px1=b*71.4/1000
   names=[n for n,s,e in [('HSA',0,12),('HBP',12,58),('ACTIVE',58,858),('HFP',858,904)] if px1>=s and px0<=e]
   phase.append({'order':int(r['order']),'line':line,'fifo':r['fifo'],'phase_ns_bounds':[a,b],'pixel_bounds':[px0,px1],'possible_phases':names,'assumption':'nominal constant period; counter transitions at programmed sync; no measured DSI/MDP skew'})
fault=[r for r in rows if int(r['fifo'],16)&0x44440000]
clean=[r for r in rows if not(int(r['fifo'],16)&0x44440000)]
first=fault[0] if fault else None
last=max((r for r in clean if first and int(r['fifo_end_ns'])<int(first['fifo_begin_ns'])),key=lambda r:int(r['fifo_end_ns']),default=None)
costs=[int(fields(l)['fine_end_ns'])-int(fields(l)['begin_ns']) for l in raw if 'probe=10 stage=fine_sample ' in l]
controls=[fields(l) for l in raw if 'probe=10 stage=first_overflow_control ' in l]
control=controls[0] if controls else None
healthy=bool(control and int(control['valid'])==7 and int(control['pll_stat'],16)&2 and not(int(control['pixel_cmd'],16)&1) and not(int(control['byte_cmd'],16)&1) and control['src_addr']=='2000' and control['src_stride']=='c80' and control['timing']=='1' and control['ctl_flush']=='0' and control['underruns']=='0')
result={'HS_WINDOW_MODEL':'UNKNOWN','FIRST_OVERFLOW_HORIZONTAL_PHASE':'UNKNOWN','PACKET_COMPLETION':'UNKNOWN','HS_AFTER_ACTIVE':'UNKNOWN','RATE_SUFFICIENCY':'UNKNOWN','MDP_CONTROL':'HEALTHY' if healthy else 'INCONCLUSIVE','NEXT_DECISION':'MORE_INSTRUMENTATION_REQUIRED','nominal_line_period_ns':period,'horizontal_direct_readback':False,'line15_origin_conditional_bounds_ns':[lo,hi],'nominal_model_consistent':valid,'conditional_samples':phase,'last_clean':last,'first_overflow':first,'first_control':control,'fast_cost_ns':{'min':min(costs) if costs else None,'median':statistics.median(costs) if costs else None,'max':max(costs) if costs else None},'fifo_empty_observations':[{'order':r['order'],'fifo':r['fifo'],'empty_mask':hex(int(r['fifo'],16)&0x11110000),'lanes':r['lanes']} for r in rows],'limitations':['No true horizontal/HS-active/per-line packet-done counter established.','Conditional phase model is not physical HS readback.','Sticky overflow cannot be retimestamped as a current new fault at each sample.','FIFO empty and STOP transitions cannot prove packet completion.','37ns headroom threshold is below microsecond capture/phase uncertainty.']}
with (run/'HS_WINDOW_METRICS.json').open('x') as f:json.dump(result,f,indent=2);f.write('\n')
selected=[l for l in raw if any(k in l for k in ['probe=10 stage=fine_summary','probe=10 stage=horizontal_observation','probe=10 stage=first_overflow_control','probe=10 stage=expanded_window','probe=10 stage=video_buffer_end'])]
for l in raw:
 if len(selected)>=25:break
 if 'TBX505X_TRACE:' in l and ('where=host_enable' in l or 'where=before_intf_enable' in l or 'stage=video_sample order=2 ' in l):selected.append(l)
with (run/'HS_WINDOW_DECISIVE_TRACES.txt').open('x') as f:f.write('\n'.join(selected[:25])+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['conditional_samples','fifo_empty_observations']},indent=2))
print('CONDITIONAL_SAMPLES='+json.dumps(phase))
