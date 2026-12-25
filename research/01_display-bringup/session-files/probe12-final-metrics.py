from pathlib import Path
import re,json
run=Path('outputs/native-probe12-stock-phy');lines=(run/'continuous-kernel.log').read_text().splitlines()
traces=[x for x in lines if 'TBX505X_TRACE:' in x]
fine=[dict(re.findall(r'(\w+)=([^ ]+)',x)) for x in traces if 'stage=fine_sample ' in x]
assert len(fine)==6 and all(not(int(x['fifo'],16)&0x44440000) for x in fine)
results=[dict(re.findall(r'(\w+)=([^ ]+)',x)) for x in traces if 'stage=packet_result ' in x]
panel=[x for x in results if 1<=int(x['seq'])<=209]
assert {int(x['seq']) for x in panel}==set(range(1,210)) and all(x['success']=='1' for x in panel)
metrics=json.loads((run/'metrics.json').read_text())
metrics['fine_records']=fine; metrics['first_209_transfer_ordinals_success']=True
metrics['first_209_transfer_ordinals_result_records']=len(panel)
metrics['first_timeout_after_start_us']=(int(metrics['first_timeout']['t1_ns'])-205681889081)/1000
metrics['observation_scope']='6 fine records lines15..19, 71 expanded video records through frame3 line29; retained diagnostics only, not continuous electrical link proof'
metrics['classification']='STOCK_PHY_TIMING_CHANGES_FAILURE_MODE'
with (run/'metrics-final.json').open('x') as f:json.dump(metrics,f,indent=2)
predicates=[lambda x:'stage=vcca_enable ' in x,
 lambda x:'stage=stock_timing_pre_video ' in x,
 lambda x:'stage=dsi_video where=host_enable ' in x,
 lambda x:'stage=video_buffer_begin ' in x,
 lambda x:'stage=fine_summary ' in x]
for order in [3,4,5,6,7,8]:predicates.append(lambda x,o=order:f'stage=fine_sample order={o} ' in x)
for order in [9,14,15,42,77]:predicates.append(lambda x,o=order:f'stage=video_sample order={o} ' in x)
for order in [1,15,77]:predicates.append(lambda x,o=order:f'stage=video_control order={o} ' in x)
predicates.extend([lambda x:'stage=video_lane order=15 ' in x,lambda x:'stage=video_buffer_end ' in x])
selected=[next(x for x in traces if pred(x)) for pred in predicates]
assert len(selected)==21
with (run/'DECISIVE_TRACES_FINAL.txt').open('x') as f:f.write('\n'.join(selected)+'\n')
print('6 FINE + 71 VIDEO RECORDS: FIFO OVERFLOW ABSENT; first 209 transfer ordinals successful; first timeout +'+str(metrics['first_timeout_after_start_us'])+' us; 21 decisive traces saved')
