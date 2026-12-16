"""Compare the driver to the unmodified CLI on independently authored inputs only."""
from pathlib import Path
import hashlib,json,subprocess,time
from parse_driver import parse
R=Path(__file__).resolve().parent
source=R/'upstream';out=R/'platform-evidence/fixture-comparison';out.mkdir(parents=True,exist_ok=False)
baseline=Path('/tmp/path-context-original-sys')
expected={'uninitialized':1,'initialized':0,'infeasible':0,'skipped-call':0,'long-chain':0}
ledger={'scope':'Authored semantic/parity fixtures only; scientific regression corpus not executed','checks':[],'passed':False}

def run(command,name,cwd):
    began=time.monotonic()
    with (out/f'{name}.stdout').open('w') as stdout,(out/f'{name}.stderr').open('w') as stderr:
        result=subprocess.run(command,cwd=cwd,stdout=stdout,stderr=stderr,timeout=180)
    return result.returncode,(out/f'{name}.stdout').read_text(),time.monotonic()-began

try:
    for name,want in expected.items():
        fixture=R/'fixtures'/f'{name}.ll'
        rc,text,elapsed=run([str(baseline),'-c','uninit','-e','ll','-d',str(fixture),'+RTS','-N2','-RTS'],f'{name}-original',source)
        baseline_count=sum(line=='Stack uninit bug' for line in text.splitlines())
        row={'fixture':name,'fixture_sha256':hashlib.sha256(fixture.read_bytes()).hexdigest(),'original_returncode':rc,'original_sat_reports':baseline_count,'expected_original_sat':want,'driver_bounds':[]}
        ledger['checks'].append(row)
        assert rc==0 and baseline_count==want,('Original CLI differs from hand-derived fixture expectation',row)
        for bound in [6,12,24]:
            rc,text,elapsed=run(['stack','exec','path-context','--',str(fixture),str(bound),'+RTS','-N2','-RTS'],f'{name}-driver-{bound}',source)
            observation=parse(text,rc)
            want_bound=1 if name=='long-chain' and bound>6 else want
            row['driver_bounds'].append({'bound':bound,'expected_sat':want_bound,'observation':observation})
            assert observation['driver_completed'] and observation['fully_resolved'],('Driver did not resolve authored fixture',name,bound)
            assert observation['counts']['sat']==want_bound,(name,bound,'Unexpected SAT count')
            if name=='infeasible':assert observation['counts']['unsat']>=1,'Infeasible path not explicitly recorded UNSAT'
            if bound==6:assert observation['counts']['sat']==baseline_count,'Default driver/CLI finding count mismatch'
    malformed=R/'fixtures/malformed.ll'
    rc,text,elapsed=run(['stack','exec','path-context','--',str(malformed),'6','+RTS','-N2','-RTS'],'malformed-driver',source)
    observation=parse(text,rc);ledger['malformed']=observation
    assert rc!=0 and not observation['driver_completed'] and not observation['fully_resolved'] and observation['driver_failures'],'Parse failure became a resolved negative'
    ledger['passed']=True
finally:
    (out/'parity-report.json').write_text(json.dumps(ledger,indent=2)+'\n')
print('All authored parity, static-bound activation and malformed-input checks passed')
