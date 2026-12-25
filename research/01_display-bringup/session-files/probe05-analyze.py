from pathlib import Path
import re
import json
root=Path.cwd()
run=root/'outputs/native-stage-b-04'
lines=(run/'kernel-live.log').read_text().splitlines()
trace=[x for x in lines if 'TBX505X_TRACE:' in x]
results=[]
for line in trace:
    if 'stage=packet_result ' not in line: continue
    values=dict(re.findall(r'(\w+)=([^ ]+)',line))
    results.append({k:int(values[k],0) for k in ['seq','tx_len','dma_len','dma_ret','success']})
assert [x['seq'] for x in results]==list(range(1,212))
assert all(x['success']==1 and x['dma_ret']==x['dma_len'] for x in results)
assert not any('ret=-16' in x or 'stage=packet_timeout' in x for x in trace)
assert not any('fn=update_config clock=' in x for x in trace)
assert all('entry_missed=0 return_missed=0' in x for x in trace if 'stage=hook_missed ' in x)
source=(root/'outputs/clock-rcg-investigation-01/source-snapshot/drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c').read_text()
on=source.split('static int inx_ili9881c_800p_on(')[1].split('static int inx_ili9881c_800p_off(')[0]
command_count=on.count('mipi_dsi_dcs_write_seq(')
assert command_count==209
patterns=[
 r'stage=probe04_ready ready=1',
 r'dsi0 seq=1 stage=transfer_entry window=transfer ',
 r'dsi0 seq=1 stage=dma_bytes_pre_kick order=.*dma_bytes=04 00 39 c0 ff 98 81 03',
 r'dsi0 seq=1 stage=irq_snapshot ',
 r'dsi0 seq=1 stage=packet_result ',
 r'dsi0 seq=1 stage=opp_drop_retained window=opp_drop ',
 r'dsi0 seq=1 stage=opp_drop_retained order=.*pixel=71400000 byte=53550000',
 r'dsi0 seq=2 stage=transfer_entry window=transfer ',
 r'dsi0 seq=2 stage=transfer_entry order=',
 r'dsi0 seq=2 stage=provider window=opp_byte .*fn=clk_byte2_determine_rate',
 r'dsi0 seq=2 stage=after_opp_byte window=opp_byte ',
 r'dsi0 seq=2 stage=after_opp_byte order=',
 r'dsi0 seq=2 stage=provider window=pixel_restore .*fn=clk_pixel_determine_rate',
 r'dsi0 seq=2 stage=after_pixel_rate window=pixel_restore ',
 r'dsi0 seq=2 stage=dma_bytes_pre_kick order=.*dma_bytes=01 00 15 80',
 r'dsi0 seq=2 stage=pre_kick window=dma_kick ',
 r'dsi0 seq=2 stage=pre_kick order=',
 r'dsi0 seq=2 stage=post_kick order=',
 r'dsi0 seq=2 stage=irq_snapshot ',
 r'dsi0 seq=2 stage=packet_result ',
 r'stage=probe04_capture records=50 dropped=0 irq_records=2',
 r'dsi0 seq=209 stage=packet_result ',
 r'dsi0 seq=210 stage=packet_result ',
 r'dsi0 seq=211 stage=packet_result ',
]
chosen=[]
for pattern in patterns:
    found=[x for x in trace if re.search(pattern,x)]
    assert len(found)==1,(pattern,len(found))
    chosen.append(found[0])
with (run/'trace-most-informative.txt').open('w',newline='\n') as f: f.write('\n'.join(chosen)+'\n')
summary={'trace_lines':len(trace),'packet_results':len(results),'last_successful_packet':211,'successful_after_packet2':209,'panel_init_commands':209,'extra_brightness_transfers':2,'first_failed_packet':None,'provider_set_rate_update_calls_in_first2':0,'provider_negative_returns':0,'screen_observation':'unchanged initially; backlight only later','causal_classification':'CLOCK_CAUSAL_CONFIRMED','post_probe_ssh':'unreachable; tablet snapshots not yet retrieved'}
with (run/'analysis.json').open('w',newline='\n') as f: json.dump(summary,f,indent=2);f.write('\n')
print(json.dumps(summary,indent=2))
