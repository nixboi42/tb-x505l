from pathlib import Path
import re,csv
src=Path('/work/tbx505x/worktrees/display-clang22-src/drivers/gpu/drm/panel/msm89x7-generated/panel-inx-ili9881c-800p.c').read_text()
dts=Path('/work/tbx505x/reference/tb-x505l-dtbo0.dts').read_text()
out=Path('/work/tbx505x/analysis/module-audit-01')
node=dts.split('qcom,mdss_dsi_inx_ili9881c_800p_video {',1)[1].split('fragment@31',1)[0]
def stock(prop):
    m=re.search(re.escape(prop)+r'\s*=\s*([<\[])(.*?)[>\]];',node,re.S)
    if not m: raise ValueError(prop)
    nums=re.findall(r'0x[0-9a-fA-F]+',m.group(2)) if m.group(1)=='<' else re.findall(r'\b[0-9a-fA-F]{2}\b',m.group(2))
    b=bytes.fromhex(''.join(x[2:].zfill(8) for x in nums)) if m.group(1)=='<' else bytes(int(x,16) for x in nums)
    cmds=[]; pos=0
    while pos<len(b):
        if pos+7>len(b): raise ValueError(f'truncated header at {pos}')
        typ,last,vc,ack,wait,hi,lo=b[pos:pos+7]; n=hi*256+lo
        if pos+7+n>len(b): raise ValueError(f'truncated payload at {pos}: {n}')
        cmds.append((typ,last,vc,ack,wait,b[pos+7:pos+7+n]))
        pos+=7+n
    return cmds
st=stock('qcom,mdss-dsi-on-command'); off=stock('qcom,mdss-dsi-off-command')
body=src.split('static int inx_ili9881c_800p_on',1)[1].split('static int inx_ili9881c_800p_off',1)[0]
pat=re.compile(r'mipi_dsi_dcs_write_seq\(dsi,\s*([^;]+)\);|(?:msleep|usleep_range)\([^;]+\);')
cmds=[]; delays=[]
for m in pat.finditer(body):
    raw=m.group(0)
    if m.group(1):
        data=bytes(int(x.strip(),0) for x in m.group(1).split(','))
        line=src[:src.find('static int inx_ili9881c_800p_on')+len('static int inx_ili9881c_800p_on')+m.start()].count('\n')+1
        cmds.append((line,raw,data,''))
    else:
        if cmds:
            line,raw0,data,_=cmds[-1];cmds[-1]=(line,raw0,data,raw)
        delays.append(raw)
rows=[]
for i,(line,raw,data,delay) in enumerate(cmds):
    typ={1:5,2:0x15}.get(len(data),0x39)
    match=i<len(st) and typ==st[i][0] and data==st[i][5]
    rows.append([i+1,line,raw,'mipi_dsi_dcs_write_buffer',f'0x{data[0]:02x}',data[1:].hex(' '),len(data)-1,len(data),f'0x{typ:02x}',st[i][0] if i<len(st) else '',st[i][5].hex(' ') if i<len(st) else '',st[i][4] if i<len(st) else '',(cmds[i-1][3] if i else '-') or '-',delay or '-', 'LPM','return negative; stop init',match])
with (out/'PANEL_COMMANDS.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t');w.writerow(['seq','source_line','source_representation','api','command_byte','parameter_bytes','parameter_length','tx_length','expected_packet_type','stock_packet_type_dec','stock_payload','stock_post_wait_ms','source_pre_delay','source_post_delay','state','error_handling','matches_stock_type_and_payload']);w.writerows(rows)
with (out/'evidence/stock-panel-decode.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t');w.writerow(['phase','seq','type','last','vc','ack','wait_ms','length','payload'])
    for phase,arr in [('on',st),('off',off)]:
        for i,(typ,last,vc,ack,wait,payload) in enumerate(arr,1): w.writerow([phase,i,f'0x{typ:02x}',last,vc,ack,wait,len(payload),payload.hex(' ')])
print('source commands',len(cmds),'stock commands',len(st),'exact type+payload matches',sum(r[-1] for r in rows),'off stock',len(off),'delays',delays)
print('mismatches',sum(not r[-1] for r in rows))
