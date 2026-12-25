from pathlib import Path
import subprocess,hashlib,shutil,tarfile,difflib,json,platform,os
root=Path.cwd();out=root/'outputs/display-freeze-01';out.mkdir(exist_ok=False)
kg=out/'known-good';kg.mkdir()
base=Path('/home/user/tbx505x/session-2026-09-27/stock-phy-build-12')
src=base/'source';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert subprocess.check_output(['git','-C',str(src),'rev-parse','HEAD']).decode().strip()=='57ea9b913b941efb86215f9997e13c8ad7172986'
assert sha(base/'objects-probe12/msm.ko')=='fcd2837c7a01ccfbb4b1f246b486ea1ed05652b48dc13726cfedb9fc46da18ba'
assert sha(root/'outputs/display-probe-12-stock-phy.tar.gz')=='d34987185c6aca20595d0945c10fbee766d723374b465a3867ed3a266587773e'
assert sha(root/'outputs/native-probe12-stock-phy-evidence-reviewed.tar.gz')=='25b0553a7732d9680f786e100de071326e4a1e27e35e28bd17270f9b844f4107'
status=subprocess.check_output(['git','-C',str(src),'status','--short']).decode()
(kg/'SOURCE_STATUS.txt').write_text(status)
tracked=subprocess.check_output(['git','-C',str(src),'diff','--binary']).decode()
untracked=subprocess.check_output(['git','-C',str(src),'ls-files','--others','--exclude-standard']).decode().splitlines()
patch=tracked
for name in untracked:
    data=(src/name).read_text()
    patch+=f'diff --git a/{name} b/{name}\nnew file mode 100644\n'+''.join(difflib.unified_diff([],data.splitlines(True),fromfile='/dev/null',tofile='b/'+name))
(kg/'SOURCE_DIFF.patch').write_text(patch)
changed=subprocess.check_output(['git','-C',str(src),'diff','--name-only']).decode().splitlines()+untracked
files=kg/'changed-source';files.mkdir()
for name in changed:
    dest=files/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src/name,dest)
for name,dest in [('build/.config','CONFIG'),('build/Module.symvers','Module.symvers'),('build/include/generated/utsrelease.h','utsrelease.h')]:shutil.copy2(base/name,kg/dest)
shutil.copytree(root/'outputs/display-probe-12-stock-phy',kg/'package')
for name in ['display-probe-12-stock-phy.tar.gz','native-probe12-stock-phy-evidence-reviewed.tar.gz','clock-topology-investigation-02-evidence.zip']:
    shutil.copy2(root/'outputs'/name,kg/name)
shutil.copytree(root/'outputs/native-probe12-stock-phy',kg/'tablet-evidence',ignore=shutil.ignore_patterns('deployment'))
shutil.copytree(root/'outputs/stock-phy-build-12',kg/'build-provenance')
tools=[]
for args in [['clang-22','--version'],['ld.lld-22','--version'],['/home/user/tbx505x/session-2026-09-27/abi-repair-01/tooling/dwarves-build/pahole','--version'],['make','--version'],['dtc','--version'],['uname','-a'],['git','--version']]:
    tools.append('$ '+' '.join(args)+'\n'+subprocess.check_output(args).decode())
(kg/'TOOLCHAIN.md').write_text('# Frozen tool versions\n\n```text\n'+'\n'.join(tools)+'```\n')
(kg/'ENVIRONMENT.json').write_text(json.dumps({'platform':platform.platform(),'source':str(src),'build':str(base/'build'),'cwd':str(root),'PATH':os.environ.get('PATH'),'CC_identity':'clang-22','source_relation':'RELATED_SOURCE'},indent=2))
(kg/'BUILD_COMMANDS.md').write_text('# Exact working build commands\n\n```sh\n'+(root/'session-files/probe12-build.sh').read_text()+'```\n')
# Self-contained full working source snapshot, including Git objects and untracked code.
archive=kg/'PROBE12_FULL_SOURCE.tar.gz'
with archive.open('xb') as f:
    subprocess.run(['tar','-czf','-','-C',str(base),'source'],stdout=f,check=True)
source_entries={}
with tarfile.open(archive) as tf:
    for m in tf:
        if m.isfile() and '/.git/' not in m.name:
            h=hashlib.sha256(tf.extractfile(m).read()).hexdigest()
            assert h==sha(base/m.name),m.name;source_entries[m.name]=h
(kg/'SOURCE_FILE_SHA256SUMS').write_text(''.join(h+'  '+name+'\n' for name,h in source_entries.items()))
(kg/'ARTIFACT_SHA256SUMS').write_text(''.join(sha(p)+'  '+p.relative_to(kg).as_posix()+'\n' for p in sorted(kg.rglob('*')) if p.is_file() and p.name!='ARTIFACT_SHA256SUMS'))
(kg/'EVIDENCE_SHA256SUMS').write_text(''.join(sha(kg/name)+'  '+name+'\n' for name in ['native-probe12-stock-phy-evidence-reviewed.tar.gz','clock-topology-investigation-02-evidence.zip']))
receipt={'source_files_verified':len(source_entries),'changed_files_preserved':len(changed),'source_archive_sha256':sha(archive),'source_diff_sha256':sha(kg/'SOURCE_DIFF.patch'),'config_sha256':sha(kg/'CONFIG'),'phase0':'KNOWN_GOOD_FREEZE_PASS'}
(kg/'FREEZE_RECEIPT.json').write_text(json.dumps(receipt,indent=2))
print(json.dumps(receipt,indent=2))
