import concurrent.futures,hashlib,json,pathlib,re,urllib.parse,urllib.request
R=pathlib.Path(__file__).resolve().parents[1];D=R/'source/x505x';D.mkdir(parents=True,exist_ok=True)
REPO='Lenovo-TB-X505X/android_kernel_lenovo_TB-X505X';API='https://api.github.com/repos/'+REPO
def get(url):
 req=urllib.request.Request(url,headers={'User-Agent':'Codex-static-power-evidence','Accept-Encoding':'identity'})
 with urllib.request.urlopen(req,timeout=35) as resp:return resp.read()
meta=json.loads(get(API));branch=meta['default_branch'];commit=json.loads(get(API+'/commits/'+urllib.parse.quote(branch,safe='')));sha=commit['sha']
(D/'repository.json').write_text(json.dumps({'url':'https://github.com/'+REPO,'metadata':meta,'commit':commit},indent=2),encoding='utf-8')
tree=json.loads(get(API+'/git/trees/'+sha+'?recursive=1'))
(D/'tree.json').write_text(json.dumps(tree,indent=2),encoding='utf-8')
entries=tree['tree'];paths=[x['path'] for x in entries if x['type']=='blob'];selected=set()
for p in paths:
 if p.startswith(('arch/arm/boot/dts/qcom/','arch/arm64/boot/dts/qcom/')) and re.search(r'p400|x505|atl|sunwoda|4850|pmi632|sdm429|sdm439|msm8953.*(?:mtp|pm)|batterydata',p,re.I):selected.add(p)
 if p.startswith('drivers/power/supply/qcom/') and re.search(r'qpnp-qg|qg-|qpnp-smb5|smb5-|step-chg|battery-profile|Kconfig|Makefile',p):selected.add(p)
 if p in ['drivers/of/of_batterydata.c','include/linux/of_batterydata.h','drivers/hwmon/qpnp-adc-common.c','drivers/hwmon/qpnp-adc-voltage.c','include/linux/qpnp/qpnp-adc.h','build_kernel.sh','AndroidKernel.mk','Makefile']:selected.add(p)
def fetch(p):
 url='https://raw.githubusercontent.com/'+REPO+'/'+sha+'/'+p
 b=get(url);dest=D/p;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
 return {'path':p,'url':url,'size':len(b),'sha256':hashlib.sha256(b).hexdigest()}
receipts=[];errors=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
 futures={pool.submit(fetch,p):p for p in sorted(selected)}
 for future in concurrent.futures.as_completed(futures):
  try:receipts.append(future.result())
  except Exception as e:errors.append({'path':futures[future],'error':str(e)})
(D/'retrieval-receipt.json').write_text(json.dumps({'repo':REPO,'branch':branch,'commit':sha,'tree_truncated':tree.get('truncated'),'selected':len(selected),'files':sorted(receipts,key=lambda x:x['path']),'errors':errors},indent=2),encoding='utf-8')
print(json.dumps({'branch':branch,'commit':sha,'tree_truncated':tree.get('truncated'),'selected':len(selected),'downloaded':len(receipts),'errors':errors},indent=2))
