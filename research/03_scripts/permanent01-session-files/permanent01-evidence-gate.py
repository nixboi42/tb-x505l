import hashlib,json,pathlib,struct
r=pathlib.Path('outputs/display-permanent-01')
abi=json.loads((r/'ARTIFACT_ABI_GATE.json').read_text())
expectednotes={}
for m in abi['modules']:
 b=(r/'package/payload/modules'/m['file']).read_bytes()
 off=struct.unpack_from('<Q',b,40)[0];es,num,si=struct.unpack_from('<HHH',b,58)
 hs=[struct.unpack_from('<IIQQQQIIQQ',b,off+i*es) for i in range(num)]
 names=b[hs[si][4]:hs[si][4]+hs[si][5]]
 for h in hs:
  n=names[h[0]:names.index(b'\0',h[0])].decode()
  if n=='.note.gnu.build-id':expectednotes[m['file']]=hashlib.sha256(b[h[4]:h[4]+h[5]]).hexdigest()
rows=[]
for i in (1,2,3):
 f=r/f'BOOT_{i}.txt'
 if not f.exists():continue
 s=f.read_text();g=(r/f'BOOT_{i}_UI_GPU.txt').read_text() if (r/f'BOOT_{i}_UI_GPU.txt').exists() else ''
 assert 'AUTOMATIC_BOOT_TECHNICAL_CHECK_PASS' in s
 for m in abi['modules']:assert m['sha256'] in s
 assert 'GL vendor: freedreno' in g and 'GL renderer: FD505' in g
 for m,h in expectednotes.items():assert h in s+g,(i,m,'live module build-id mismatch')
 assert 'active=1' in s and '800x1280' in s and 'renderD128' in s
 d=s.split('FULL_DMESG',1)[1]
 bad=[x for x in d.splitlines() if any(w in x.lower() for w in ('fifo overflow','mdp underrun','dpu underrun'))]
 assert not bad,bad
 bid=next(x.split('=',1)[1] for x in s.splitlines() if x.startswith('BOOT_ID='))
 rows.append({'boot':i,'boot_id':bid,'technical':'PASS','freedreno':'FD505','DRM':['card1','renderD128'],'module_notes':'exact ELF build IDs match','observed_timeout_messages':[x for x in (s+g).splitlines() if 'timeout' in x.lower()]})
assert len({x['boot_id'] for x in rows})==len(rows)
out={'boots':rows,'expected_loaded_module_note_sha256':expectednotes,'gate':'PASS' if len(rows)==3 else 'PARTIAL'}
(r/'AUTOMATIC_BOOT_EVIDENCE_GATE.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
