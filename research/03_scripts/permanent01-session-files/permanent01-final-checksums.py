import hashlib,pathlib
r=pathlib.Path('outputs/display-permanent-01')
lines=[]
for f in sorted(r.rglob('*')):
 if f.is_file() and f.name!='FILE_SHA256SUMS':
  h=hashlib.sha256(f.read_bytes()).hexdigest();lines.append(h+'  '+f.relative_to(r).as_posix())
(r/'FILE_SHA256SUMS').write_text('\n'.join(lines)+'\n')
print('FINAL_EVIDENCE_FILES='+str(len(lines)))
print('FINAL_REPORT_SHA256='+hashlib.sha256((r/'PERMANENT_DISPLAY_RESULT.md').read_bytes()).hexdigest())
print('FILE_SHA256SUMS_SHA256='+hashlib.sha256((r/'FILE_SHA256SUMS').read_bytes()).hexdigest())
