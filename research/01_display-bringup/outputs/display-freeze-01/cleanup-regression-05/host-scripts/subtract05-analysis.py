from pathlib import Path
import json,re
a=Path.cwd()/'outputs/display-freeze-01/cleanup-regression-05'
lines=(a/'kernel-live.txt').read_text(encoding='utf-8').splitlines()
trace=[l for l in lines if 'TBX505X_TRACE:' in l]
for marker in ['stage=analog_on','stage=stock_timing_pre_video','stage=video_buffer_begin','stage=fine_summary','stage=fb_sample','stage=lm_ctl','stage=sspp']:
 assert not any(marker in l for l in trace),marker
assert not any(re.search(r'stage=(packet|packet_result|packet_timeout|xfer|xfer_pm|xfer_rate|xfer_enable|irq|provider|hook|hook_window|hook_missed) ',l) for l in trace)
def values(field):
 return [int(m[1],0) for l in trace for m in [re.search(r'\b'+field+r'=(0x[0-9a-f]+|-?\d+)\b',l)] if m]
providers=[]
for l in trace:
 if 'stage=provider ' in l:
  fields=dict(re.findall(r'\b([a-z_]+)=([^\s]+)',l));providers.append(fields)
boot=re.search(r'FRESH_BOOT_ID=([^\s]+)',(a/'fresh-baseline-returned.txt').read_text(encoding='utf-8'))[1]
result={'fresh_boot_id':boot,'trace_lines':len(trace),'B1_direct_logs_absent':True,'provider_probe_telemetry_absent':True,
 'FIFO_overflow':'UNKNOWN (no SET_A early-video sampler; no replacement measurement)',
 'MDP_underrun':'UNKNOWN (SET_A removed; normal warnings separately preserved)',
 'frame_progression':'UNKNOWN','full_209_packet_completion':'UNKNOWN (B1 command log removed)',
 'PLL_lock_samples':len(values('lock')),'PLL_lock_values':sorted(set(values('lock'))),
 'pixel_UPDATE_values':sorted(set(values('p_update'))),'pixel_UPDATE_samples':len(values('p_update')),
 'byte_UPDATE_values':sorted(set(values('b_update'))),'byte_UPDATE_samples':len(values('b_update')),
 'pixel_rates':sorted(set(values('pixel'))),'byte_rates':sorted(set(values('byte'))),
 'VCO_ccf_values':sorted(set(values('vco_ccf'))),'VCCA_lines':[l for l in trace if 'stage=vcca_enable' in l],
 'hook_windows':[l for l in trace if 'stage=hook_window' in l],
 'provider_records':providers,'provider_execution_returns':'UNKNOWN (provider probes removed; no replacement telemetry)',
 'power_rate_PLL_lines':[l for l in trace if 'stage=power_rate' in l or 'stage=pll_lock' in l],
 'dropped_or_missed_lines':[l for l in trace if 'stage=missed' in l or 'dropped=' in l]}
for n,v in [('TRACE_ALL.txt','\n'.join(trace)+'\n'),('TRACE_ANALYSIS.json',json.dumps(result,indent=2))]:
 with (a/n).open('x',encoding='utf-8') as f:f.write(v)
print(json.dumps({k:v for k,v in result.items() if k not in ['provider_records','hook_windows','power_rate_PLL_lines','dropped_or_missed_lines']},indent=2))
