"""Offline evidence analysis only. No build or tablet access."""
from pathlib import Path, PurePosixPath
import hashlib,json,re,tarfile,statistics
run=Path('outputs/native-stage-b-07'); archive=run/'tablet-state.tar.gz'
expected='34749ffae0e476ed0bd83a5a821a810a415c5f92a5c54a2539b70943b1fdaf5d'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(archive)==expected
dest=run/'tablet-state-unpacked'
if dest.exists():assert not any(dest.iterdir()),'refuse overwrite extracted evidence'
else:dest.mkdir()
with tarfile.open(archive) as tf:
 for m in tf.getmembers():
  p=PurePosixPath(m.name);assert not p.is_absolute() and '..' not in p.parts and (m.isdir() or m.isfile())
 tf.extractall(dest)
state=dest/'state/native-stage-b-07'
live=(run/'kernel-live.log').read_text();full=(state/'final-post-probe/dmesg.txt').read_text()
raw=[s for s in live.splitlines() if 'TBX505X_TRACE:' in s]
p8=[s for s in raw if 'TBX505X_TRACE: probe=08 ' in s]
def fields(s):return dict(re.findall(r'(\w+)=([^ ]+)',s))
def st(stage):return [s for s in p8 if 'stage='+stage+' ' in s]
fine=[fields(s) for s in st('fine_sample')];samples=[fields(s) for s in st('video_sample')]
controls={int(fields(s)['order']):fields(s) for s in st('video_control')}
lanes={int(fields(s)['order']):fields(s) for s in st('video_lane')}
begin=fields(st('video_buffer_begin')[0]);end=fields(st('video_buffer_end')[0]);summary=fields(st('fine_summary')[0])
assert len(st('video_buffer_begin'))==1 and begin['records']==end['records']=='75'
assert len(fine)==4 and summary['stop_reason']=='1' and summary['max_read_ns']=='6876'
assert begin['dropped']==end['dropped']=='1'
allorders=sorted(set(int(s['order']) for s in fine+samples));assert allorders==list(range(1,76))
assert all(s['valid']=='1' and s['clear_ops']=='0' for s in fine+samples)
last,first=fine[-2:];assert last['fifo']=='11111000' and first['fifo']=='44441000'
assert first['timeout']=='0' and first['order']=='6'
onset=[int(last['fifo_ns']),int(first['fifo_ns'])]
fault=controls[6];assert fault['fault_control']=='1' and fault['src_addr']=='2000' and fault['src_stride']=='c80'
assert fault['src_format']=='236ff' and fault['src_size']=='5000320' and lanes[6]['underruns']=='0'
timeout=next(s for s in samples if int(s['timeout1'],16)&1)
prev=next(s for s in samples if int(s['order'])==int(timeout['order'])-1)
timeout_onset=[int(prev['t2_ns']),int(timeout['t1_ns'])]
late=json.loads(next(s.split('=',1)[1] for s in (run/'retained-readonly-fb.txt').read_text().splitlines() if s.startswith('RETAINED_READ_ONLY_FB_JSON=')))
assert late['active_scanout'] is False and late['retained_fb_id']==63 and late['bytes']==4096
assert late['nonzero_bytes']==late['nonblack_pixels']==0 and late['sha256']==hashlib.sha256(bytes(4096)).hexdigest()
fb=[fields(s) for s in raw if 'probe=07 stage=fb_sample ' in s]
assert all(s['nonblack_pixels']=='0' and s['nonzero_bytes']=='0' and s['bytes']=='576' for s in fb)
rcs={n:(state/(n+'.rc')).read_text().strip() for n in ['ubwc_config','panel_inx_ili9881c_800p','msm-insmod']};assert set(rcs.values())=={'0'}
msm_sha='8ed1e924b6816899facae9e434ba66277801716314ab277776bb7df8f491cf17'
assert sha(Path('outputs/display-probe-08/payload/modules/msm.ko'))==msm_sha
commands=[]
for s in raw:
 m=re.search(r'dsi0 seq=(\d+) stage=packet_result type=0x([0-9a-f]+).*?success=(\d+)',s)
 if m:commands.append({'seq':int(m[1]),'type':int(m[2],16),'success':int(m[3])})
assert len({c['seq'] for c in commands if 1<=c['seq']<=209 and c['success']==1})==209
coarse=[s for s in samples if s['trigger']=='3'];spacing=[(int(b['begin_ns'])-int(a['begin_ns']))/1000 for a,b in zip(coarse,coarse[1:])]
gaps=[{'before_order':a['order'],'after_order':b['order'],'spacing_us':(int(b['begin_ns'])-int(a['begin_ns']))/1000} for a,b in zip(coarse,coarse[1:]) if int(b['begin_ns'])-int(a['begin_ns'])>750000]
metrics={'boot_id':(state/'expected-boot-id').read_text().strip(),'msm_sha256':msm_sha,'this_module':'0x500','module_rcs':rcs,
 'tablet_archive_sha256':expected,'trace_lines_live':len(raw),'trace_lines_dmesg':sum('TBX505X_TRACE:' in s for s in full.splitlines()),'probe08_trace_lines':len(p8),'probe08_lines_missing_dmesg':sum(s.split('TBX505X_TRACE:',1)[1] not in full for s in p8),
 'video_buffer_begin':begin,'video_buffer_end':end,'fine_summary':summary,'fine_samples':fine,'video_samples':samples,'video_controls':controls,'video_lanes':lanes,
 'overflow_onset_bound_ns':onset,'overflow_onset_width_us':(onset[1]-onset[0])/1000,'timeout_onset_bound_ns':timeout_onset,'timeout_first_sample':timeout,'timeout_last_clean_sample':prev,
 'minimum_overflow_before_timeout_us':(timeout_onset[0]-onset[1])/1000,'fine_line_positions':[s['line'] for s in fine],'fine_spacing_us':[(int(b['begin_ns'])-int(a['begin_ns']))/1000 for a,b in zip(fine,fine[1:])],
 'coarse_spacing_us_min_median_max':[min(spacing),statistics.median(spacing),max(spacing)],'coarse_large_gaps':gaps,'framebuffer_early':fb,'framebuffer_retained_inactive':late,
 'panel_commands_1_to_209_success':209,'dmesg_ring_wrapped':not any('seq=1 stage=packet_result ' in s for s in full.splitlines()),
 'result':{'FIRST_ABNORMAL_EVENT':'FIFO_OVERFLOW','ORDERING':'FIFO_OVERFLOW_FIRST','LAST_CLEAN_LINE':'frame1 15..16','FIRST_OVERFLOW_LINE':'frame1 17..17','ACTIVE_RELATION':'onset bracket straddles programmed line16; first observation early active line17, exact onset/cause unresolved','LANE_ORDERING':'all four first visible in one word; physical simultaneity/order unknown','FIFO_OCCUPANCY':'NOT_EXPOSED','PACKETIZER':'NOT_EXPOSED; video_busy/progression only','ELECTRICAL_HS_ACTIVE':'NOT_EXPOSED','MDP':'healthy sampled control, no underrun at edge','FRAMEBUFFER':'zero sampled windows; later inactive retained allocation, no whole-frame/UI assertion','NEXT_DECISION':'MORE_INSTRUMENTATION_REQUIRED'},
 'screen_observation':'Line of green pixels on top appeared before button press; user then pressed button and confirmed controllable backlight.',
 'notes':'First video lifecycle only; captured *_ns establish events, deferred journal timestamps do not. One timer-forward overrun reported. No extra module insertion, agent-driven wake/blank, retry, unload, rebuild, fix or second reboot.'}
selected=[]
for s in raw:
 f=fields(s);stage=f.get('stage');order=int(f.get('order','0')) if f.get('order','0').isdigit() else 0
 if 'probe=08 ' in s and (stage in ['video_buffer_begin','fine_summary','fine_sample','video_buffer_end'] or (stage=='video_sample' and order in [1,2,6,7,12,13,39,74]) or (stage=='video_control' and order in [1,6,13]) or (stage=='video_lane' and order in [1,6,13])):selected.append(s)
 elif 'probe=06 stage=dsi_video where=before_intf_enable ' in s and not any('stage=dsi_video' in t for t in selected):selected.append(s)
 elif 'probe=07 stage=fb_sample where=post_first_commit ' in s and not any('stage=fb_sample' in t for t in selected):selected.append(s)
assert 15<=len(selected)<=25,len(selected)
def save(name,data):
 with (run/name).open('x',newline='\n') as f:f.write(data)
save('metrics-final.json',json.dumps(metrics,indent=2)+'\n')
save('dmesg.txt',full);save('TBX505X_TRACE-all.txt','\n'.join(raw)+'\n');save('TBX505X_TRACE-probe08-complete.txt','\n'.join(p8)+'\n');save('DECISIVE_TRACE_LINES-final.txt','\n'.join(selected)+'\n')
contexts=set();lines=live.splitlines()
for i,s in enumerate(lines):
 if 'TBX505X_TRACE: probe=08 ' in s:contexts.update(range(max(0,i-2),min(len(lines),i+3)))
save('PROBE08_TRACE_CONTEXT.txt','\n'.join(lines[i] for i in sorted(contexts))+'\n')
print(json.dumps({k:metrics[k] for k in ['boot_id','module_rcs','trace_lines_live','trace_lines_dmesg','probe08_trace_lines','probe08_lines_missing_dmesg','overflow_onset_bound_ns','overflow_onset_width_us','timeout_onset_bound_ns','minimum_overflow_before_timeout_us','coarse_spacing_us_min_median_max','coarse_large_gaps','result']},indent=2));print('DECISIVE_LINES='+str(len(selected)))
