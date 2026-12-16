"""Account for every observation emitted by the measurement driver."""
from pathlib import Path
import json
PREFIX='PATH_CONTEXT_JSON\t'

def parse(stdout,returncode):
    events=[];errors=[]
    for line in stdout.splitlines():
        if line.startswith(PREFIX):events.append(json.loads(line[len(PREFIX):]))
        elif line.startswith('PATH_CONTEXT_EXECUTION_ERROR\t'):errors.append(line.split('\t',1)[1])
    starts=[e for e in events if e['event']=='start'];ends=[e for e in events if e['event']=='terminal'];static=[e for e in events if e['event']=='static_finished']
    failures=[e for e in events if e['event']=='driver_failure']
    candidates={};results={}
    for event in events:
        if event['event'] not in ['candidate','result']:continue
        target=candidates if event['event']=='candidate' else results
        key=event['candidate_id']
        if key in target:raise ValueError('Duplicate candidate/result ID')
        target[key]=event
    if set(results)-set(candidates):raise ValueError('Result lacks corresponding candidate')
    if any(e['state'] not in ['sat','unsat','solver_failed','exception','driver_timeout'] for e in results.values()):raise ValueError('Unknown solver state')
    complete=(returncode==0 and len(starts)==len(ends)==len(static)==1 and not errors and not failures and set(candidates)==set(results) and len(candidates)==ends[0]['candidates']==static[0]['candidates'])
    return {'driver_completed':complete,'fully_resolved':complete and all(e['state'] in ['sat','unsat'] for e in results.values()),'returncode':returncode,'start':starts,'terminal':ends,'static':static,'execution_errors':errors,'driver_failures':failures,'candidate_count':len(candidates),'result_count':len(results),'counts':{state:sum(e['state']==state for e in results.values()) for state in ['sat','unsat','solver_failed','exception','driver_timeout']},'candidates':[{'candidate':e,'result':results.get(k)} for k,e in sorted(candidates.items())],'interpretation':'Completion is bounded enumeration with original suppression semantics, not absence of bugs. SAT needs review; UNSAT is path/assumption-specific; failed outcomes remain inconclusive.'}

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('stdout');p.add_argument('returncode',type=int);p.add_argument('output');a=p.parse_args()
    target=Path(a.output)
    if target.exists():raise FileExistsError('Do not overwrite a first result')
    target.write_text(json.dumps(parse(Path(a.stdout).read_text(),a.returncode),indent=2)+'\n')
