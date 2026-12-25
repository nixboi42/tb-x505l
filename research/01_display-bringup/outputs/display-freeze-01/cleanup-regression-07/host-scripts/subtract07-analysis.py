from pathlib import Path
import json,re
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-07'
trace=[l for l in (a/'kernel-live.txt').read_text(encoding='utf-8').splitlines() if 'TBX505X_TRACE:' in l]
assert not any(re.search(r'stage=(provider|hook|hook_window|irq_snapshot|probe04_capture|transfer_entry|transfer_exit|packet|xfer) ',l) for l in trace)
assert not trace, 'Unexpected surviving trace instrumentation'
result={'fresh_boot_id':re.search(r'FRESH_BOOT_ID=([^\s]+)',(a/'fresh-baseline-returned.txt').read_text(encoding='utf-8'))[1],'trace_lines':len(trace),'retained_C2_lines':trace,'command_RCG_UPDATE':'UNKNOWN (C1 removed)','DMA_IRQ_DONE':'UNKNOWN (C1 removed)','provider_returns':'UNKNOWN (provider probes removed)','FIFO_frame_MDP':'UNKNOWN (removed instrumentation)','full_209_command_runtime_count':'UNKNOWN'}
for n,v in [('TRACE_ALL.txt','\n'.join(trace)+'\n'),('TRACE_ANALYSIS.json',json.dumps(result,indent=2))]:
 with (a/n).open('x',encoding='utf-8') as f:f.write(v)
print(json.dumps({k:v for k,v in result.items() if k!='retained_C2_lines'},indent=2))
