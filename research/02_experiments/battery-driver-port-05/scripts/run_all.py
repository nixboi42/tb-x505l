"""Offline reproduction; production source checks intentionally exit2 and keep the gate closed."""
import pathlib,subprocess,json
R=pathlib.Path(__file__).resolve().parents[1]
programs=[('scripts/collect.py',0),('scripts/audit.py',0),('scripts/extract_donor.py',0),
          ('scripts/run_donor_tests.py',0),('tests/state_machine.py',0),('tests/raw_guard.py',0),
          ('scripts/source_checks.py',2),('scripts/reports.py',0),('scripts/polish.py',0),
          ('scripts/field_writers.py',0),('scripts/verify.py',0),('scripts/seal.py',0)]
for name,expected in programs:
    p=subprocess.run(['python3',str(R/name)],text=True,capture_output=True)
    print(name,'exit',p.returncode,'expected',expected,flush=True)
    assert p.returncode==expected,p.stdout+p.stderr
