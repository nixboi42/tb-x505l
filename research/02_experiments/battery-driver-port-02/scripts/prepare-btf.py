import pathlib, subprocess, hashlib, json, os, sys
R=pathlib.Path(__file__).resolve().parents[1]
W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-a-src')
B=W.parent/'battery-phase-a-build'
P=pathlib.Path('/home/user/tbx505x/session-2026-09-27/build/display-probe-02-resume1/vmlinux')
tool='/home/user/tbx505x/session-2026-09-27/abi-repair-01/tooling/dwarves-build/pahole'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
env=os.environ.copy();env['PATH']='/usr/lib/llvm-22/bin:'+env['PATH'];env['LLVM_OBJCOPY']='llvm-objcopy'
flags=['-j4','--btf_features=encode_force,var,float,enum64,decl_tag,type_tag,optimized_func,consistent_func,decl_tag_kfuncs',
       '--btf_features=attributes','--btf_features=layout','--lang_exclude=rust']
cmd=[tool,'-J',*flags,str(B/'vmlinux')]
record={'source_vmlinux':str(P),'source_sha256':sha(P),'isolated_copy_initial_sha256':sha(B/'vmlinux'),'command':cmd,
        'flags_source':'target scripts/Makefile.btf, pahole version 131',
        'flags_source_sha256':sha(W/'scripts/Makefile.btf')}
assert record['source_sha256']==record['isolated_copy_initial_sha256']
with (R/'build/04-btf-base.log').open('w') as f:
    f.write('COMMAND: '+' '.join(cmd)+'\n');f.flush()
    ret=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,env=env).returncode
record.update(returncode=ret,isolated_copy_final_sha256=sha(B/'vmlinux'),original_unchanged=sha(P)==record['source_sha256'])
(R/'build/btf-base-receipt.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2));sys.exit(ret)
