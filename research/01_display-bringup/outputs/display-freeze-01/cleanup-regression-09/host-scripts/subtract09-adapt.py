from pathlib import Path
r=Path(__file__).resolve().parent
for name in ['bootstrap.sh','build.sh','package.py','tools.py','reboot.sh','fresh-check.sh','stop-logger.sh','analysis.py','bundle.py']:
 s=(r/('subtract07-'+name)).read_text()
 s=s.replace('cleanup-regression-build-07','cleanup-regression-build-09').replace('cleanup-regression-build-06','cleanup-regression-build-07')
 s=s.replace('cleanup-regression-07','cleanup-regression-09').replace('cleanup-regression-06','cleanup-regression-07')
 s=s.replace('subtract07','subtract09').replace('objects-subtract07','objects-subtract09')
 s=s.replace('cleanup-c2-07','cleanup-counter-09').replace('cleanup-c1-06','cleanup-c2-07').replace('CLEANUP_C2_07','CLEANUP_COUNTER_09').replace('REGRESSION_07','REGRESSION_09')
 s=s.replace('C2_MODULE_BUILD_COMPLETE','COUNTER_MODULE_BUILD_COMPLETE').replace('C2_SOURCE_GATE_PASS','COUNTER_SOURCE_GATE_PASS')
 s=s.replace('c2-only.patch','counter-only.patch')
 s=s.replace('c9dfab4435bbba089301a3df2d570089e3246fc9bcb0e093f7a00bd1e4326071','7f991c4092d7283920bf48e71b21e74501178d887b06b6a55b2a7963e6e8eb73')
 s=s.replace('736f4e8f2599cbcae7ef4f67df37f66bc84210820abfc02ee49aeea8ef58a98e','1a1acc2bac9ebe6a24393def85939cf864d043ec5a7e9ed443fe61b353e9c5e4')
 s=s.replace('97292cda2a48a638594ba10ae934ac7c4e1a37887c41a8a99314c75686a20643','fc22543c950f69f0349bad3331c022580d345faf633cd2bc7c335fd4eb5a1afe')
 s=s.replace('<UUID>','<UUID>')
 s=s.replace('C2_NOT_CAUSAL_AS_A_GROUP','COUNTER_INCREMENTS_NOT_CAUSAL').replace('C2_CONTAINS_CAUSAL_BEHAVIOR','COUNTER_INCREMENTS_CAUSAL_STRONGLY_SUPPORTED').replace('C2_CONTRIBUTES','COUNTER_INCREMENTS_CONTRIBUTE')
 if name=='package.py':
  s=s.replace("sha(prior/'c1-only_V2.patch')", "sha(out.parent/'cleanup-regression-06/c1-only_V2.patch'),sha(prior/'c2-only.patch')")
  s=s.replace(' + counter-only.patch',' + subtract07 c2-only.patch + counter-only.patch')
 if name=='bundle.py':
  s=s.replace("a.parent/'cleanup-regression-07/c1-only_V2.patch'", "a.parent/'cleanup-regression-06/c1-only_V2.patch'")
  s=s.replace("if decision['classification']=='COUNTER_INCREMENTS_NOT_CAUSAL':\n working", "shutil.copyfile(a.parent/'cleanup-regression-07/c2-only.patch',a/'PRIOR_C2_SUBTRACTION.patch')\nif decision['classification']=='COUNTER_INCREMENTS_NOT_CAUSAL':\n working")
  s=s.replace(' + counter-only.patch', ' + PRIOR_C2_SUBTRACTION.patch + counter-only.patch')
 with (r/('subtract09-'+name)).open('x',newline='\n') as f:f.write(s)
