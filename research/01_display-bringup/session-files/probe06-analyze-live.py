from pathlib import Path
import collections, json, re
run=Path('outputs/native-stage-b-05')
lines=(run/'kernel-live.log').read_text().splitlines()
traces=[s for s in lines if 'TBX505X_TRACE:' in s]
scan=[s for s in traces if 'probe=06 ' in s]
results=[]
for s in traces:
    if 'stage=packet_result ' not in s:continue
    fields=dict(re.findall(r'(\w+)=(\S+)',s))
    results.append({k:int(fields[k],0) for k in ['seq','type','tx_len','dma_len','dma_ret','success']})
entries=[int(re.search(r'seq=(\d+)',s)[1]) for s in traces if 'stage=xfer ' in s]
metrics={'authoritative_source':'kernel-live.log (preserves early lines overwritten in final dmesg)','live_trace_lines':len(traces),'live_scanout_lines':len(scan),'live_imageblit_lines':sum('stage=imageblit_' in s for s in scan),'xfer_entries':len(entries),'xfer_sequence_max':max(entries),'packet_results':len(results),'packet_results_success':sum(s['success']==1 for s in results),'packet_results_failed':[s for s in results if s['success']!=1 or s['dma_ret']<0],'stages':dict(collections.Counter(re.search(r'stage=(\S+)',s)[1] for s in scan)),'init_through_seq211_results':sum(s['seq']<=211 for s in results),'retained_clock_controls':sum('stage=opp_drop_retained ' in s for s in traces),'boot_ids_in_health':sorted(set(re.findall(r'boot=([^\n]+)',(run/'health-live.log').read_text())))}
with (run/'metrics-reviewed.json').open('x') as f:json.dump(metrics,f,indent=2)
with (run/'TBX505X_TRACE-live-all.txt').open('x') as f:f.write('\n'.join(traces)+'\n')
with (run/'TBX505X_TRACE-live-scanout.txt').open('x') as f:f.write('\n'.join(scan)+'\n')
chosen=[]
def add(pattern,index=0):
    found=[s for s in traces if pattern in s]
    assert found, pattern
    chosen.append(found[index])
for p in ['stage=fbdev_alloc','stage=atomic where=tail_entry','stage=connector where=tail_entry','stage=plane where=tail_entry','stage=lm_ctl','stage=sspp','stage=dsi_video where=host_enable','seq=2 stage=packet_result','stage=intf where=encoder_enable_done','stage=vblank_control','stage=intf where=before_intf_enable','stage=dsi_video where=before_intf_enable','stage=display_irq_preclear','stage=intf where=after_intf_enable','stage=intf where=flush_wait_success','stage=dsi_video where=flush_wait_success']:
    add(p)
add('stage=intf where=vsync_first2',-1)
add('stage=dsi_video where=vsync_first2',-1)
add('stage=intf where=vsync8')
add('stage=dsi_video where=vsync8')
add('seq=1 stage=opp_drop_retained order=')
add('seq=1 stage=after_clock_release order=')
add('seq=211 stage=packet_result')
assert len(chosen)==23
chosen.sort(key=lambda s:int(re.search(r' ns=(\d+)',s)[1]))
with (run/'DECISIVE_TRACE_LINES_LIVE.txt').open('x') as f:f.write('\n'.join(chosen)+'\n')
print(json.dumps(metrics,indent=2))
