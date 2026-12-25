import concurrent.futures,hashlib,json,pathlib,re,shutil,urllib.request
R=pathlib.Path(__file__).resolve().parents[1];OLD=R.parent/'battery-bringup-02/source/x505x';D=R/'source/stock';D.mkdir(parents=True,exist_ok=True)
meta=json.loads((OLD/'retrieval-receipt.json').read_text());sha=meta['commit'];repo=meta['repo'];tree=json.loads((OLD/'tree.json').read_text());paths={e['path'] for e in tree['tree'] if e['type']=='blob'}
for n in ['repository.json','tree.json','retrieval-receipt.json']:shutil.copyfile(OLD/n,D/n)
seeds=['qpnp-smb5.c','smb5-lib.c','smb5-lib.h','smb5-reg.h','qpnp-qg.c','qg-util.c','qg-soc.c','qg-sdam.c','qg-battery-profile.c','qg-profile-lib.c','fg-alg.c','pmic-voter.c','battery.c','step-chg-jeita.c','storm-watch.c','schgm-flash.c','Kconfig','Makefile']
selected={'drivers/power/supply/qcom/'+x for x in seeds}
selected|={p for p in paths if p.startswith('drivers/power/supply/qcom/') and p.endswith('.h')}
selected|={p for p in paths if p in ['drivers/of/of_batterydata.c','drivers/power/supply/power_supply_core.c','drivers/power/supply/power_supply_sysfs.c','drivers/platform/msm/qpnp-revid.c','drivers/hwmon/qpnp-adc-common.c','drivers/hwmon/qpnp-adc-voltage.c','drivers/hwmon/qpnp-adc-tm.c','drivers/hwmon/qpnp-adc-tm-common.c','drivers/hwmon/qpnp-adc-tm-hc.c','include/linux/power_supply.h','include/linux/of_batterydata.h']}
selected|={p for p in paths if p.startswith('include/linux/') and re.search(r'qpnp|pmic-voter|batterydata|qg|fg-alg|storm-watch|schgm|msm_usb|usb_bam|usb_notify|msm_ext_display',p)}
selected|={p for p in paths if p in ['drivers/usb/phy/phy-msm-usb.c','drivers/usb/phy/phy-msm-usb.h','init/main.c','arch/arm64/configs/msm8937_defconfig','drivers/power/supply/Kconfig','drivers/hwmon/Kconfig','drivers/platform/msm/Kconfig','drivers/of/Kconfig']}
selected|={p for p in paths if p in ['include/uapi/linux/ioctl.h','arch/arm64/include/uapi/asm/ioctl.h','include/uapi/asm-generic/ioctl.h']}
receipts={};errors=[]
def fetch(p):
 dest=D/p;old=OLD/p
 if old.exists():b=old.read_bytes();origin='prior pinned evidence'
 else:
  url='https://raw.githubusercontent.com/'+repo+'/'+sha+'/'+p
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Codex-static-driver-audit'}),timeout=40) as resp:b=resp.read()
  origin=url
 dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
 return {'path':p,'sha256':hashlib.sha256(b).hexdigest(),'size':len(b),'origin':origin}
for round_no in range(6):
 todo=sorted(selected-set(receipts));todo=[p for p in todo if p in paths]
 if not todo:break
 with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
  futs={pool.submit(fetch,p):p for p in todo}
  for fut in concurrent.futures.as_completed(futs):
   try:r=fut.result();receipts[r['path']]=r
   except Exception as e:errors.append({'path':futs[fut],'error':str(e)})
 for p in list(receipts):
  body=(D/p).read_text(encoding='utf-8',errors='replace')
  for delim,name in re.findall(r'^\s*#\s*include\s*([<"])([^>"\n]+)',body,re.M):
   candidate=('include/'+name) if delim=='<' else str(pathlib.PurePosixPath(p).parent/name)
   if candidate in paths:
    # Preserve all direct includes of driver/provider code and private headers;
    # generic system header transitive closure belongs to the kernel itself.
    if not p.startswith('include/') or re.search(r'qpnp|pmic-voter|batterydata|qg-|fg-alg|schgm|msm_usb',p):selected.add(candidate)
receipt={'repo':repo,'commit':sha,'branch':meta['branch'],'source_version':'4.9.122 related source, not authenticated S001149 production source','files':sorted(receipts.values(),key=lambda x:x['path']),'errors':errors,'selection':'SMB5/QG build objects, private headers/provider sources and direct public headers; generic kernel header transitive closure not replicated'}
(D/'dependency-retrieval-receipt.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
print(json.dumps({'files':len(receipts),'errors':errors,'commit':sha},indent=2))
