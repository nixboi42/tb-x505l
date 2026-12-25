from pathlib import Path
import hashlib,tarfile,re,json
run=Path('outputs/native-probe12-stock-phy');archive=run/'tablet-state.tar.gz'
expected=re.search(r'^([0-9a-f]{64})  /root/.+tablet-state.tar.gz$',(run/'final-preserve.txt').read_text(),re.M).group(1)
assert hashlib.sha256(archive.read_bytes()).hexdigest()==expected
target=run/'tablet-state';target.mkdir(exist_ok=True)
with tarfile.open(archive) as tf:
    for m in tf.getmembers():
        assert not m.name.startswith('/') and '..' not in Path(m.name).parts and (m.isfile() or m.isdir())
    tf.extractall(target)
state=target/'state/native-probe12-stock-phy';text=(run/'continuous-kernel.log').read_text()
lines=text.splitlines();traces=[x for x in lines if 'TBX505X_TRACE:' in x]
with (run/'trace-continuous.txt').open('x') as f:f.write('\n'.join(traces)+'\n')
rows=[]
for line in traces:
    if 'stage=video_sample ' not in line:continue
    row=dict(re.findall(r'(\w+)=([^ ]+)',line));row['raw']=line;rows.append(row)
assert rows and len([x for x in traces if 'stage=stock_timing_pre_video' in x])==1
readback=next(x for x in traces if 'stage=stock_timing_pre_video' in x)
assert 'hs0=0x85 trail=0x49 req=0x7' in readback
fifo_mask=0x44440000
overflow=[x for x in rows if int(x['fifo1'],16)&fifo_mask or int(x['fifo2'],16)&fifo_mask]
timeout=[x for x in rows if int(x['timeout1'],16)&1 or int(x['timeout2'],16)&1]
controls=[dict(re.findall(r'(\w+)=([^ ]+)',x)) for x in traces if 'stage=video_control ' in x]
lanes=[dict(re.findall(r'(\w+)=([^ ]+)',x)) for x in traces if 'stage=video_lane ' in x]
facts={'PHY_READBACK':'MATCH','readback':readback,'trace_lines_continuous':len(traces),'video_samples':len(rows),
       'FIRST_FIFO_OVERFLOW':'ABSENT' if not overflow else overflow[0],
       'HS_TX_TIMEOUT':'PRESENT' if timeout else 'ABSENT','first_timeout':timeout[0] if timeout else None,
       'last_clean_timeout':rows[rows.index(timeout[0])-1] if timeout else rows[-1],
       'max_sampled_frame':max(int(x['frame_end']) for x in rows),
       'PLL_LOCK_all_samples':all(int(x['pll_stat'],16)&1 for x in controls),
       'pixel_UPDATE_all_clear':all(not(int(x['pixel_cmd'],16)&1) for x in controls),
       'byte_UPDATE_all_clear':all(not(int(x['byte_cmd'],16)&1) for x in controls),
       'underruns_all_zero':all(x['underruns']=='0' for x in lanes),'tablet_state_sha256':expected,
       'msm_rc':(state/'msm-insmod.rc').read_text().strip(),
       'ubwc_rc':(state/'ubwc_config.rc').read_text().strip(),'panel_rc':(state/'panel_inx_ili9881c_800p.rc').read_text().strip()}
with (run/'metrics.json').open('x') as f:json.dump(facts,f,indent=2)
print(json.dumps(facts,indent=2))
# Exact full decisive trace lines (no reconstructed text).
selected=[]
def take(predicate,count=1):
    for x in traces:
        if predicate(x) and x not in selected:
            selected.append(x);count-=1
            if count==0:break
for stage in ['stock_timing_pre_video','vcca','runtime','vco','dsi_video','scanout','source']:
    take(lambda x,s=stage:s in x)
for order in [1,2,3,4,5,6,14,15,42,76,77]:
    take(lambda x,o=order:f'stage=video_sample order={o} ' in x)
for order in [1,15,77]:take(lambda x,o=order:f'stage=video_control order={o} ' in x)
take(lambda x:'stage=video_lane order=15 ' in x)
take(lambda x:'stage=video_buffer_end ' in x)
selected=selected[:25]
with (run/'DECISIVE_TRACES.txt').open('x') as f:f.write('\n'.join(selected)+'\n')
