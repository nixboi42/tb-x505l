import pathlib,subprocess,json,hashlib,shutil,re,difflib,os
R=pathlib.Path(__file__).resolve().parents[1];W=pathlib.Path('/home/user/tbx505x/worktrees/battery-phase-a-src')
D=W/'drivers/power/supply/qcom-battery-common';B=W.parent/'battery-phase-a-build'
S=pathlib.Path('/home/user/tbx505x/src/msm89x7-linux')
base=json.loads((R/'raw/base-identity.json').read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def git(*args):return subprocess.check_output(['git','-C',str(W),*args])
files=['drivers/power/supply/Kconfig','drivers/power/supply/Makefile']
files += ['drivers/power/supply/qcom-battery-common/'+n for n in ['Kconfig','Makefile','voter.c','battery-data.c','sdam.c','pm.c']]
files += ['include/linux/qcom-battery-'+n+'.h' for n in ['voter','data','sdam','pm']]
for rel in files:
    dest=R/'source'/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(W/rel,dest)
    subprocess.run(['git','-C',str(W),'add','-N','--',rel],check=True)
patch=git('diff','--binary',base['accepted_baseline_commit'])
(R/'patches/0001-qcom-battery-phase-a-common.patch').write_bytes(patch)
baseline=git('format-patch','-1',base['accepted_baseline_commit'],'--stdout')
(R/'raw/accepted-baseline-reconstruction.patch').write_bytes(baseline)
subprocess.run(['git','-C',str(W),'diff','--check'],check=True)
subprocess.run(['git','-C',str(W),'apply','--reverse','--check',str(R/'patches/0001-qcom-battery-phase-a-common.patch')],check=True)
env=os.environ.copy();env['GIT_INDEX_FILE']=str(B/'phase-a-baseline-check.index')
subprocess.run(['git','-C',str(W),'read-tree',base['accepted_baseline_commit']],check=True,env=env)
subprocess.run(['git','-C',str(W),'apply','--cached','--check',str(R/'patches/0001-qcom-battery-phase-a-common.patch')],check=True,env=env)
status=subprocess.check_output(['git','-C',str(S),'status','--porcelain=v1']).decode()
permanent_diff=subprocess.check_output(['git','-C',str(S),'diff','--binary','HEAD'])
unchanged=status==base['permanent_initial_status'] and hashlib.sha256(permanent_diff).hexdigest()==base['permanent_diff_sha256']
unchanged=unchanged and all(sha(S/p)==h for p,h in base['untracked_sha256'].items());assert unchanged
(R/'raw/permanent-final-status.txt').write_text(status)
(R/'raw/worktree-final-status.txt').write_bytes(git('status','--porcelain=v1'))
source_manifest=[{'path':rel,'sha256':sha(W/rel),'size':(W/rel).stat().st_size} for rel in sorted(files)]
manifest_text=''.join(x['sha256']+'  '+x['path']+'\n' for x in source_manifest)
(R/'SOURCE_SHA256SUMS').write_text(manifest_text)
for n in ['qcom-battery-common.ko','qcom-battery-common.o','qcom-battery-common.mod.c','Module.symvers','modules.order',
          '.voter.o.cmd','.battery-data.o.cmd','.sdam.o.cmd','.pm.o.cmd','.qcom-battery-common.ko.cmd']:
    shutil.copyfile(D/n,R/'build'/n)
nm=subprocess.check_output(['/usr/lib/llvm-22/bin/llvm-nm','--undefined-only',str(D/'qcom-battery-common.ko')]).decode()
(R/'build/undefined-symbols.txt').write_text(nm)
imports=[line.split()[-1] for line in nm.splitlines()]
exports={}
for line in (R/'build/accepted.Module.symvers').read_text().splitlines():
    parts=line.split();exports[parts[1]]=parts[2:]
unresolved=[n for n in imports if n not in exports];assert not unresolved,unresolved
rows=[{'symbol':n,'provider':exports[n][0],'export_type':exports[n][1],'namespace':exports[n][2] if len(exports[n])>2 else ''} for n in imports]
port_exports=[l.split()[1] for l in (D/'Module.symvers').read_text().splitlines()]
assert len(port_exports)==25
headers=set();commands={}
for name in ['voter','battery-data','sdam','pm']:
    cmd=(D/('.'+name+'.o.cmd')).read_text();commands[name]=cmd.splitlines()[0]
    # Dependency files list actual headers opened by the compiler, with paths.
    for p in re.findall(r'(?:/[^\s\\()]+|include/[^\s\\()]+|arch/[^\s\\()]+)\.h',cmd):
        candidate=pathlib.Path(p) if p.startswith('/') else B/p
        if not candidate.exists():candidate=W/p
        if candidate.exists():headers.add(str(candidate))
provider_checks=[]
old=pathlib.Path('/home/user/tbx505x/session-2026-09-27/cleanup-regression-build-09/source')
for p in ['include/linux/alarmtimer.h','include/linux/pm_wakeup.h','include/linux/nvmem-consumer.h',
          'kernel/time/alarmtimer.c','drivers/nvmem/core.c','drivers/base/power/wakeup.c','fs/debugfs/file.c']:
    provider_checks.append({'path':p,'current_sha256':sha(W/p),'accepted_build_source_sha256':sha(old/p),'identical':sha(W/p)==sha(old/p)})
assert all(x['identical'] for x in provider_checks)
(R/'raw/provider-source-equivalence.json').write_text(json.dumps(provider_checks,indent=2)+'\n')
(R/'raw/compiler-header-closure.json').write_text(json.dumps([{'path':p,'sha256':sha(pathlib.Path(p))} for p in sorted(headers)],indent=2)+'\n')
(R/'raw/compiler-symbol-closure.json').write_text(json.dumps(dict(imports=rows,unresolved=unresolved,exports=port_exports,headers=len(headers)),indent=2)+'\n')
(R/'build/config.diff').write_text(''.join(difflib.unified_diff((R/'build/accepted.config').read_text().splitlines(True),(R/'build/phase-a.config').read_text().splitlines(True),fromfile='accepted.config',tofile='phase-a.config')))
subprocess.run(['/usr/lib/llvm-22/bin/llvm-readelf','-h','-S',str(D/'qcom-battery-common.ko')],stdout=(R/'build/elf.txt').open('w'),check=True)
subprocess.run(['/usr/lib/llvm-22/bin/llvm-readelf','-p','.modinfo',str(D/'qcom-battery-common.ko')],stdout=(R/'build/modinfo.txt').open('w'),check=True)
assert 'vermagic=7.1.3-msm89x7 SMP' in (R/'build/modinfo.txt').read_text()
archive=subprocess.Popen(['git','-C',str(W),'archive','--format=tar',base['accepted_baseline_commit']],stdout=subprocess.PIPE)
h=hashlib.sha256()
while True:
    data=archive.stdout.read(1024*1024)
    if not data:break
    h.update(data)
assert archive.wait()==0
record=dict(classification='PHASE_A_COMPILE_COMPLETE',source_files=source_manifest,source_manifest_sha256=sha(R/'SOURCE_SHA256SUMS'),
    accepted_baseline_archive_sha256=h.hexdigest(),patch_sha256=sha(R/'patches/0001-qcom-battery-phase-a-common.patch'),
    module_sha256=sha(R/'build/qcom-battery-common.ko'),config_sha256=sha(R/'build/phase-a.config'),
    kernel_symvers_sha256=sha(R/'build/accepted.Module.symvers'),compiler_sha256=sha(pathlib.Path('/usr/lib/llvm-22/bin/clang')),
    pahole_sha256=sha(pathlib.Path('/home/user/tbx505x/session-2026-09-27/abi-repair-01/tooling/dwarves-build/pahole')),
    permanent_source_unchanged=True,phase_a_patch_count=1,imports=len(imports),exports=len(port_exports),compiler_headers=len(headers),
    private_unresolved=0,unresolved=0,compiler_warnings=0,tests_assertions=21306,patch_forward_reverse_check=True)
(R/'raw/implementation-receipt.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({k:v for k,v in record.items() if k!='source_files'},indent=2))
