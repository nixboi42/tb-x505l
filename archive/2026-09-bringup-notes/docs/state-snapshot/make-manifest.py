#!/usr/bin/env python3
import csv, hashlib, os, re, subprocess
from pathlib import Path
root=Path('/work/tbx505x')
base=root/'artifacts/test-bundles/tbx505x-test-bundles/display-cold-01'
scan=[base,root/'artifacts/known-good/clang22-critical',root/'artifacts/known-good/tbx505x-native-handoff',root/'artifacts/recovery',root/'firmware/extracted',root/'stock-images/tb-x505l-backup',root/'analysis/tbx505x-venus-forensics/firmware-extracted/2022/linux']
extra=[root/'reference/tbx505x-kernel-reference/config-7.1.3-msm89x7',Path('/work/builds/tbx505x/display-clang22-repro/.config'),Path('/home/parallels/.local/var/pmbootstrap/chroot_rootfs_qcom-msm89x7/boot/vmlinuz'),Path('/home/parallels/.local/var/pmbootstrap/chroot_rootfs_qcom-msm89x7/boot/sdm429-lenovo-tbx505x.dtb'),Path('/home/parallels/.local/var/pmbootstrap/chroot_rootfs_qcom-msm89x7/boot/lk2nd.img'),Path('/home/parallels/.local/var/pmbootstrap/chroot_rootfs_qcom-msm89x7/boot/config')]
paths=[]
for d in scan:
    paths += [p for p in d.rglob('*') if p.is_file() and not p.is_symlink()]
paths += [p for p in extra if p.is_file()]
fields=['path','size_bytes','sha256','file_type','arch','kernel_release','vermagic','provenance','classification','static_validation','deployed','hardware_observed','notes']
out=root/'docs/ARTIFACT_MANIFEST.tsv'
with out.open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t'); w.writeheader()
    for p in sorted(set(paths)):
        h=hashlib.sha256()
        with p.open('rb') as inp:
            for chunk in iter(lambda:inp.read(8*1024*1024),b''): h.update(chunk)
        sha=h.hexdigest(); typ=subprocess.run(['file','-b',str(p)],capture_output=True,text=True).stdout.strip().replace('\t',' ')
        arch='AArch64' if ('aarch64' in typ.lower() or 'ARM64' in typ) else ('ARM' if 'ARM' in typ else '')
        vermagic=''; sec=''
        if p.suffix=='.ko':
            mi=subprocess.run(['readelf','-p','.modinfo',str(p)],capture_output=True,text=True).stdout
            m=re.search(r'vermagic=([^\n]+)',mi)
            if m: vermagic=m.group(1).strip().split(']')[-1].strip()
            ss=subprocess.run(['readelf','-SW',str(p)],capture_output=True,text=True).stdout
            sec=','.join(x for x in ['.BTF','.BTF.ext','.BTF.base'] if re.search(r'\]\s+'+re.escape(x)+r'\s',ss))
        rel=vermagic.split(' ')[0] if vermagic else ''
        classification='UNCLASSIFIED'; deployed='UNKNOWN'; observed='UNKNOWN'; note=''
        if sha=='c62ef2a9c5787e8b14f645bc0ab174b460892e2bbc45190bbd76ca485f76db4b': classification='FAILED_DO_NOT_DEPLOY'; deployed='HANDOFF_FACT:yes'; observed='HANDOFF_FACT:failed boot/loss of SSH'; note='Hash overrides known-good directory name.' if '/known-good/' in str(p) else 'Failed full Image; do not deploy.'
        elif sha=='7d87a32cb6533f59ae14ea423885d65922fbdaad720493d5edcb759060d15d81': classification='EXPERIMENTAL_DO_NOT_DEPLOY'; note='Instrumented msm module associated with failed Image.'
        elif sha in {'4eeb4cce8d3c4e4614e2b282240229adfdd4d7e5c92df5334b38d751ba2d634d','af8baf374627c388484ced7e52833580d8861edb2d08c6bfc44586e9e556b4b6','785c64308e1a9b71257be9fd610440a2e84fa6b681c49d82919f85d678f013d6','397959eb4620fe7583f1094a2ec279b54d15bc32405b058f3cea7bc02cb1b953'}: classification='REVIEWED_REFERENCE'; note='Identity verified locally; successful hardware operation not independently established.'
        elif 'instrumented-clock-probe-01' in str(p): classification='EXPERIMENTAL'
        elif '/stock-images/' in str(p): classification='STOCK_REFERENCE'
        elif '/firmware/' in str(p): classification='FIRMWARE_REFERENCE'
        elif '/recovery/' in str(p): classification='RECOVERY_EVIDENCE'
        elif '/boot/' in str(p): classification='PMOS_CHROOT_BASELINE'
        provenance=str(p.parent)
        validation='SHA256+file';
        if p.suffix=='.ko': validation += '+ELF_modinfo+BTF_sections'; note=(note+' ' if note else '')+'BTF sections: '+(sec or 'none')
        w.writerow(dict(path=str(p),size_bytes=p.stat().st_size,sha256=sha,file_type=typ,arch=arch,kernel_release=rel,vermagic=vermagic,provenance=provenance,classification=classification,static_validation=validation,deployed=deployed,hardware_observed=observed,notes=note))
print(out,len(paths))
