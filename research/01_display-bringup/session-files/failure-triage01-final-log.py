"""Offline final journal extraction and module-state comparison."""
from pathlib import Path
import re,json,collections
base=Path('outputs/display-freeze-01/failure-triage-01/raw')
text=(base/'final-boot-preservation.txt').read_text(encoding='utf-8',errors='replace')
assert 'BOOT_ID <UUID>' in text
assert text.rstrip().endswith('CURRENT_BOOT_PRESERVATION_PASS')
journal=text.split('KERNEL_JOURNAL_BEGIN',1)[1].split('KERNEL_JOURNAL_END',1)[0]
regex=re.compile(r'^\[\s*(\d+\.\d+)\].*?(Goodix-TS.*Error (reading|writing) (\d+) bytes (?:from|to) (0x[0-9a-f]+): (-?\d+))$',re.M)
rows=[(m[1],m[3],m[4],m[5],m[6],m[2]) for m in regex.finditer(journal)]
with (base/'final-journal-goodix-errors.tsv').open('x',newline='\n') as f:
    f.write('uptime\toperation\tbytes\tregister\terrno\tmessage\n')
    for row in rows:f.write('\t'.join(row)+'\n')
def modules(value):
    section=value.split('MODULES_BEGIN',1)[1].split('MODULES_END',1)[0]
    return {r.split()[0]:r.split() for r in section.strip().splitlines()}
first=modules((base/'current-boot-preservation.txt').read_text(encoding='utf-8',errors='replace'));last=modules(text)
result={'boot_id':'<UUID>','final_capture_start':text.splitlines()[0],'final_capture_end':text.split('CAPTURE_END ',1)[1].splitlines()[0],'journal_goodix_error_records':len(rows),'first_error':rows[0],'last_error':rows[-1],'errno_counts':dict(collections.Counter(r[4] for r in rows)),'module_names_unchanged':set(first)==set(last),'custom_module_identity_rows':{k:last[k] for k in ['msm','ubwc_config','panel_inx_ili9881c_800p','goodix_ts']},'custom_module_addresses_unchanged':all(first[k][-2:]==last[k][-2:] for k in ['msm','ubwc_config','panel_inx_ili9881c_800p','goodix_ts'])}
with (base/'final-capture-verification.json').open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps(result,indent=2))
