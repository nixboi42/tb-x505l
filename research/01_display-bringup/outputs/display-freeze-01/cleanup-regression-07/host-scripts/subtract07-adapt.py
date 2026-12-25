from pathlib import Path
root=Path(__file__).resolve().parent
for name in ['bootstrap.sh','build.sh','package.py','tools.py','reboot.sh','fresh-check.sh','stop-logger.sh','analysis.py','bundle.py','binary-review.sh','revalidate.sh']:
 s=(root/('subtract06-'+name)).read_text()
 # Shift experiment-specific identifiers, not historical ancestry.
 s=s.replace('cleanup-regression-build-06','cleanup-regression-build-07').replace('cleanup-regression-build-05','cleanup-regression-build-06')
 s=s.replace('cleanup-regression-06','cleanup-regression-07').replace('cleanup-regression-05','cleanup-regression-06')
 s=s.replace('subtract06','subtract07').replace('objects-subtract06','objects-subtract07')
 s=s.replace('cleanup-c1-06','cleanup-c2-07').replace('CLEANUP_C1_06','CLEANUP_C2_07').replace('REGRESSION_06','REGRESSION_07')
 s=s.replace('C1_','C2_').replace('c1-only_V2.patch','c2-only.patch').replace('c1-only.patch','c2-only.patch')
 s=s.replace('SOURCE_AFTER_RECEIPT_V2.json','SOURCE_AFTER_RECEIPT.json').replace('STATIC_CORRECTION.md','STATIC_REVIEW.md').replace('build-resumed.log','build.log')
 s=s.replace('80c8db455ddb8f2f94ad6d5c90076835a59d73e50baf5c35b2daeae11276bb81','c9dfab4435bbba089301a3df2d570089e3246fc9bcb0e093f7a00bd1e4326071')
 s=s.replace('410f15ac6029e535cbda990a0401084291e0405c35a59bd3e3d3df6bec1809d7','736f4e8f2599cbcae7ef4f67df37f66bc84210820abfc02ee49aeea8ef58a98e')
 s=s.replace('d7e607bc7f5533384666d3cc3939766121bfe3e5226666b87bcd2b1257e5530b','97292cda2a48a638594ba10ae934ac7c4e1a37887c41a8a99314c75686a20643')
 s=s.replace('<UUID>','<UUID>')
 if name=='package.py':
  s=s.replace("prior/'cleanup-provider-05.tar.gz'","prior/'cleanup-c1-06.tar.gz'").replace("prior/'CLEANUP_REGRESSION_05_EVIDENCE.tar.gz'","prior/'CLEANUP_REGRESSION_06_EVIDENCE.tar.gz'")
  s=s.replace("sha(prior/'provider-probes-only.patch')","sha(out.parent/'cleanup-regression-05/provider-probes-only.patch'),sha(prior/'c1-only_V2.patch')")
  s=s.replace(' + c2-only.patch',' + subtract06 c1-only_V2.patch + c2-only.patch')
 with (root/('subtract07-'+name)).open('x',newline='\n') as f:f.write(s)
