"""Conservative field-to-writer and reverse-direct-call index; unknown masks stay open."""
import pathlib,json,re
R=pathlib.Path(__file__).resolve().parents[1]
regs=json.loads((R/'queries/register-map.json').read_text());writers=json.loads((R/'queries/writers.json').read_text())
edges=json.loads((R/'queries/reverse-call-graph.json').read_text())['edges'];const=regs['constants'];rows=[]
def maskvalue(expr):
    expr=re.sub(r'\(u8\)','',expr)
    for key in sorted(const,key=len,reverse=True):expr=re.sub(r'\b'+key+r'\b',str(const[key]),expr)
    if not re.fullmatch(r'[0-9xXa-fA-F\s()|&~<>+\-]+',expr):return None
    try:return eval(expr,{'__builtins__':{}},{})
    except Exception:return None
def ancestors(name):
    seen={name};front=[name]
    while front:
        b=front.pop()
        for a,c in edges:
            if c==b and a not in seen:seen.add(a);front.append(a)
    return sorted(seen)
for group in regs['groups']:
    name=group['name'];ps=[p['parameter'] for p in regs['parameters'] if p['reg']==name]
    candidates=[]
    for w in writers:
        if not w['file'].startswith('raw/donor/qcom/'):continue
        a=w['arguments'];callee=w['callee']
        if len(a)<2:continue
        addressed=re.search(r'\b'+name+r'\b',a[1])
        param=callee=='smblib_set_charge_param' and any('param.'+p in a[1] for p in ps)
        if not addressed and not param:continue
        value=maskvalue(a[2]) if callee=='smblib_masked_write' else 255
        candidates.append(dict(writer=w,possible_mask=value,mask_proof='constant evaluated' if value is not None else 'UNKNOWN dynamic mask; conservatively include all fields'))
    for field in group['fields'] or [dict(name=name,mask=255,shift=0)]:
        sites=[x for x in candidates if x['possible_mask'] is None or field['mask'] is None or x['possible_mask']&field['mask']]
        rows.append(dict(register=name,address=group['address'],field=field['name'],mask=field['mask'],writers=sites,
                         reverse_direct_call_functions=sorted(set(x for site in sites for x in ancestors(site['writer']['function']))),
                         closure='UNPROVEN: indirect power_supply/voter/notifier/IRQ and autonomous/external ownership require manual closure' if sites else 'No writer found in bounded source; silicon access/external ownership NOT excluded'))
(R/'queries/field-writers.json').write_text(json.dumps(rows,indent=2)+'\n')
report=['\n\n## Per-field writer index\n','Every captured SMB5 register/field is indexed here. Known constant masks filter sites; dynamic masks conservatively retain all possible fields. The detailed JSON records API arguments, conditional scope, mask uncertainty and reverse direct-call ancestors. This remains lexical evidence, with the indirect callback boundaries described above. Extra JEITA/IRQ/flash/OTG rows use the manual resolutions in the map.\n',
        '| Address | Field | Direct writer functions / sites | Reverse direct-call ancestors |\n| --- | --- | --- | --- |']
for row in rows:
    address='UNKNOWN' if row['address'] is None else f"0x{row['address']:04x}"
    sites='; '.join(f"{x['writer']['function']} ({x['writer']['file']}:{x['writer']['line']}; mask={x['mask_proof']})" for x in row['writers']) or 'None in bounded source; external ownership not excluded'
    report.append('| '+address+' | '+row['field']+' | '+sites+' | '+', '.join(row['reverse_direct_call_functions'])+' |')
p=R/'REGISTER_WRITER_CLOSURE.md';s=p.read_text();heading='\n\n## Per-field writer index\n'
if heading in s:s=s[:s.index(heading)]
p.write_text(s+'\n'.join(report)+'\n')
print(json.dumps(dict(indexed_fields=len(rows),fields_with_named_writers=sum(bool(x['writers']) for x in rows),unclosed_fields=len(rows)),indent=2))
