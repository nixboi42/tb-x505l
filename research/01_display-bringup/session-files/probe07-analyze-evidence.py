"""Offline Probe-07 analysis; never connects to tablet or changes source."""
from pathlib import Path, PurePosixPath
import hashlib, json, re, tarfile, statistics

run=Path('outputs/native-stage-b-06')
archive=run/'tablet-state.tar.gz'
expected='2c5d2cbdab0552deda493618f7cacc6e9d23f55c5ae672f540283d2106d92cd1'
assert hashlib.sha256(archive.read_bytes()).hexdigest()==expected
dest=run/'tablet-state-unpacked'
fresh=not dest.exists()
if fresh:dest.mkdir()
with tarfile.open(archive) as tf:
    for m in tf.getmembers():
        p=PurePosixPath(m.name)
        assert not p.is_absolute() and '..' not in p.parts and (m.isdir() or m.isfile())
    if fresh:tf.extractall(dest)
    else:
        # Resume a stopped offline analysis without replacing extracted evidence.
        for m in tf.getmembers():
            if m.isfile():assert (dest/m.name).read_bytes()==tf.extractfile(m).read(),m.name
state=dest/'state/native-stage-b-06'
full=(state/'final-post-probe/dmesg.txt').read_text()
live=(run/'kernel-live.log').read_text()
raw=[s for s in full.splitlines() if 'TBX505X_TRACE:' in s]
p7=[s for s in live.splitlines() if 'TBX505X_TRACE: probe=07 ' in s]
samples=[]; controls={}; lanes={}; fb=[]
def fields(line): return dict(re.findall(r'(\w+)=([^ ]+)',line))
for line in p7:
    f=fields(line)
    if f['stage']=='video_sample':
        for k in ['order','trigger','change','valid','begin_ns','end_ns','frame','line','frame_end','line_end','f1_ns','t1_ns','f2_ns','t2_ns','clear_ops']:f[k]=int(f[k])
        for k in ['fifo1','fifo2','timeout1','timeout2','status','intr','mask','ctrl','vid0','vid1','lane_status','lane_ctrl','lane_swap','phyerr','ack','clk']:f[k]=int(f[k],16)
        samples.append(f)
    elif f['stage']=='video_control':controls[int(f['order'])]=f
    elif f['stage']=='video_lane':lanes[int(f['order'])]=f
    elif f['stage']=='fb_sample':fb.append(f)
begin=fields(next(s for s in p7 if 'stage=video_buffer_begin ' in s))
end=fields(next(s for s in p7 if 'stage=video_buffer_end ' in s))
assert [s['order'] for s in samples]==list(range(1,len(samples)+1))
assert len(samples)==int(begin['records'])==int(end['records'])==72
assert begin['dropped']==end['dropped']=='0'
assert all(s['valid']==1 and s['clear_ops']==0 for s in samples)
baseline=samples[0]
assert baseline['fifo1']==baseline['fifo2']==0x11111000 and baseline['timeout1']==baseline['timeout2']==0
overflow=next(s for s in samples if s['fifo1']&0x44440000 or s['fifo2']&0x44440000)
timeout=next(s for s in samples if s['timeout1']&1 or s['timeout2']&1)
assert overflow['timeout1']==overflow['timeout2']==0 and overflow['order']<timeout['order']
previous=samples[overflow['order']-2]; timeout_previous=samples[timeout['order']-2]
enable=next(s for s in samples if s['trigger']==2)
late=json.loads(next(s.split('=',1)[1] for s in (run/'late-readonly-fb.txt').read_text().splitlines() if s.startswith('READ_ONLY_FB_SAMPLE_JSON=')))
assert late['active_fb_id']==int(fb[0]['fb'])==63
assert late['nonzero_bytes']==late['nonblack_pixels']==0
assert late['sha256']==hashlib.sha256(bytes(1536)).hexdigest()
for f in fb:assert f['bytes']=='576' and f['nonzero_bytes']==f['nonblack_pixels']=='0' and f['fnv1a32']=='20e0d2c5'
timer_controls={c['hs_timer'] for c in controls.values()}; lp_controls={c['lp_timer'] for c in controls.values()}
assert timer_controls=={'ffff'} and lp_controls=={'ffffffff'}
fault_control=controls[overflow['order']]
assert fault_control['fault_control']=='1' and fault_control['src_addr']=='2000' and fault_control['src_stride']=='c80'
assert lanes[overflow['order']]['underruns']=='0'
module_rcs={n:(state/(n+'.rc')).read_text().strip() for n in ['ubwc_config','panel_inx_ili9881c_800p','msm-insmod']}
assert set(module_rcs.values())=={'0'}
msm_sha='d0e8a53e4c7523b8f4c69ebe798c521ab78657efd2ca70c2912d3658eae2a5cd'
assert hashlib.sha256(Path('outputs/display-probe-07/payload/modules/msm.ko').read_bytes()).hexdigest()==msm_sha
timer_intervals=[b['begin_ns']-a['begin_ns'] for a,b in zip([s for s in samples if s['trigger']==3],[s for s in samples if s['trigger']==3][1:])]
metrics={
 'boot_id':(state/'expected-boot-id').read_text().strip(),
 'module_rcs':module_rcs,'msm_sha256':msm_sha,'this_module':'0x500',
 'tablet_archive_sha256':expected,'trace_lines_dmesg':len(raw),'trace_lines_live':sum('TBX505X_TRACE:' in s for s in live.splitlines()),
 'probe07_trace_lines':len(p7),'probe07_lines_missing_live':sum(s.split('TBX505X_TRACE:',1)[1] not in live for s in p7),
 'probe07_lines_missing_dmesg':sum(s.split('TBX505X_TRACE:',1)[1] not in full for s in p7),
 'video_buffer_begin':begin,'video_buffer_end':end,'video_samples':samples,'video_controls':controls,'video_lanes':lanes,
 'framebuffer_early':fb,'framebuffer_late':late,'ordering':'FIFO_OVERFLOW_FIRST',
 'overflow_first_sample':overflow,'overflow_last_clean_sample':previous,
 'timeout_first_sample':timeout,'timeout_last_clean_sample':timeout_previous,
 'overflow_onset_bound_ns':[previous['f2_ns'],overflow['f1_ns']],
 'timeout_onset_bound_ns':[timeout_previous['t2_ns'],timeout['t1_ns']],
 'overflow_first_observed_after_enable_us':(overflow['f1_ns']-enable['begin_ns'])/1000,
 'timeout_first_observed_after_enable_us':(timeout['t1_ns']-enable['begin_ns'])/1000,
 'timeout_onset_after_enable_us':[(timeout_previous['t2_ns']-enable['begin_ns'])/1000,(timeout['t1_ns']-enable['begin_ns'])/1000],
 'minimum_observed_overflow_before_timeout_us':(timeout_previous['t2_ns']-overflow['f1_ns'])/1000,
 'sample_read_us_min_max': [min((s['end_ns']-s['begin_ns'])/1000 for s in samples),max((s['end_ns']-s['begin_ns'])/1000 for s in samples)],
 'timer_spacing_us_min_median_max':[min(timer_intervals)/1000,statistics.median(timer_intervals)/1000,max(timer_intervals)/1000],
 'hs_timer':{'raw':'0x0000ffff','threshold':65535,'resolution':0,'stop_enable':0,'duration':'UNKNOWN: unit/resolution and arm/reload semantics not established'},
 'lp_timer':{'raw':'0xffffffff','lp_rx_threshold':65535,'bta_threshold':65535,'durations':'UNKNOWN'},
 'first_fault_control':fault_control,
 'result':{'FRAMEBUFFER_CONTENT':'ZERO/BLACK (sampled windows only)','VIDEO_START':'PROVEN (engine/MDP progress, not successful on-glass output)','FIRST_ABNORMAL_EVENT':'FIFO_OVERFLOW','ORDERING':'FIFO_OVERFLOW_FIRST','EVENT_LOCATION':'UNKNOWN exact onset; first observed ACTIVE_START frame1 line42..44, last clean line5..6 spans active boundary16','FIFO_LANES':'all four first observed in sample4; individual ordering/simultaneity unresolved','PACKETIZER':'UNKNOWN: exposed state insufficient','LANE_STATE':'UNKNOWN: STOPSTATE transitions observed, electrical HS progress not exposed','MDP_CONTROL':'YES at sampled failure, bounded control only','NEXT_DECISION':'MORE_DSI_INSTRUMENTATION_REQUIRED'},
 'screen_observation':'Backlight only / same green point',
 'capture_notes':'Journal prefix is deferred-emission time; all event timing uses captured *_ns fields. Host logger deliberately closed after preservation. No retry/reboot/unload/fix after this probe.'}
assert metrics['probe07_lines_missing_live']==0
commands=[]
# The bounded dmesg ring wrapped during retained parent tracing. The continuous
# off-tablet stream is authoritative for early commands and preserves them.
for s in live.splitlines():
    m=re.search(r'dsi0 seq=(\d+) stage=packet_result type=0x([0-9a-f]+).*?success=(\d+)',s)
    if m:commands.append({'seq':int(m[1]),'type':int(m[2],16),'success':int(m[3])})
metrics['panel_commands_1_to_209_success']=len({c['seq'] for c in commands if 1<=c['seq']<=209 and c['success']==1})
assert metrics['panel_commands_1_to_209_success']==209
metrics['panel_packet_result_records_1_to_209']=len([c for c in commands if 1<=c['seq']<=209])
metrics['dmesg_ring_wrapped']=not any('seq=1 stage=packet_result ' in s for s in raw)
for name,data in [('dmesg.txt',full),('TBX505X_TRACE-all.txt','\n'.join(raw)+'\n'),('TBX505X_TRACE-probe07-complete.txt','\n'.join(p7)+'\n')]:
    if (run/name).exists():assert (run/name).read_text()==data
    else:
        with (run/name).open('x',newline='\n') as f:f.write(data)
with (run/'metrics-final.json').open('x',newline='\n') as f:json.dump(metrics,f,indent=2)
# 24 unmodified raw evidence lines; complete sequence remains in the full logs.
selected=[]
for s in p7:
    f=fields(s); stage=f['stage']; order=int(f.get('order','0'))
    if (stage=='fb_sample' and f['where'] in ['before_native_input','post_first_commit']) or stage in ['video_buffer_begin','video_buffer_end'] or (stage=='video_sample' and order in [1,2,3,4,5,10,11,34,37,70,71,72]) or (stage=='video_control' and order in [1,4,11]) or (stage=='video_lane' and order in [1,4,11,37]):selected.append(s)
assert 15<=len(selected)<=25, len(selected)
with (run/'DECISIVE_TRACE_LINES-final.txt').open('x',newline='\n') as f:f.write('\n'.join(selected)+'\n')
print(json.dumps({k:metrics[k] for k in ['boot_id','module_rcs','trace_lines_dmesg','trace_lines_live','probe07_trace_lines','probe07_lines_missing_live','overflow_onset_bound_ns','timeout_onset_bound_ns','minimum_observed_overflow_before_timeout_us','sample_read_us_min_max','timer_spacing_us_min_median_max','result']},indent=2))
print('DECISIVE_LINES='+str(len(selected))+'; OFF_TABLET_ARCHIVE_AND_TRACE_VERIFY_PASS')
