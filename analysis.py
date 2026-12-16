"""Replay the prospectively fixed escalation rule; never infer missing negatives."""
from pathlib import Path
import json
BOUNDS=[6,12,24]

def site(candidate,path):
 return (path,candidate['function'],candidate['path'][-1] if candidate['path'] else '<missing-block>',candidate['instruction_index'])

def sites(job,path):
 return {site(c['candidate'],path) for c in job['observation']['candidates'] if c.get('result') and c['result']['state']=='sat'}

def advance(job):
 o=job['observation'];return not o['driver_completed'] or not o['fully_resolved'] or any(c.get('result',{}).get('state')!='sat' for c in o['candidates'])

def analyze(ledger):
 lookup={(j['path'],j['bound']):j for j in ledger['jobs']};assert len(lookup)==len(ledger['jobs'])==69
 files=[]
 for item in ledger['workload']['files']:
  path=item['path'];visited=[6]
  if advance(lookup[path,6]):
   visited.append(12)
   if advance(lookup[path,12]):visited.append(24)
  baseline=lookup[path,24];target=sites(baseline,path);reported=set().union(*(sites(lookup[path,b],path) for b in visited));cost=sum(lookup[path,b]['observation']['candidate_count'] for b in visited);always=baseline['observation']['candidate_count'];complete=all(lookup[path,b]['observation']['driver_completed'] and lookup[path,b]['observation']['fully_resolved'] for b in BOUNDS)
  files.append({'path':path,'source_label':item['source_label'],'complete_all_bounds':complete,'visited_bounds':visited,'long_reported_sites':len(target),'retained_long_sites':len(target&reported),'lost_long_sites':len(target-reported),'extra_observed_sites':len(reported-target),'target_sites':[list(s) for s in sorted(target)],'lost_sites':[list(s) for s in sorted(target-reported)],'replay_candidate_attempts':cost,'always24_candidate_attempts':always,'attempt_difference':cost-always,'attempts_exact':complete,'bounds':[{'bound':b,'driver_completed':lookup[path,b]['observation']['driver_completed'],'fully_resolved':lookup[path,b]['observation']['fully_resolved'],'counts':lookup[path,b]['observation']['counts'],'candidates':lookup[path,b]['observation']['candidate_count'],'reported_sites':len(sites(lookup[path,b],path)),'whole_job_timeout':lookup[path,b]['whole_job_timeout']} for b in BOUNDS]})
 valid=all(f['complete_all_bounds'] for f in files);target=sum(f['long_reported_sites'] for f in files);retained=sum(f['retained_long_sites'] for f in files)
 return {'primary_state':'complete' if valid else 'incomplete','primary':{'long_sites_lost':sum(f['lost_long_sites'] for f in files),'attempt_difference_replay_minus_always24':sum(f['attempt_difference'] for f in files)} if valid else None,'observed_diagnostics':{'target_long_sites':target,'retained_long_sites':retained,'observed_retention_fraction':retained/target if target else None,'lost_long_sites':sum(f['lost_long_sites'] for f in files),'replay_candidate_events':sum(f['replay_candidate_attempts'] for f in files),'always24_candidate_events':sum(f['always24_candidate_attempts'] for f in files),'complete_files':sum(f['complete_all_bounds'] for f in files),'scope':'Observed fixed-corpus reports; if primary incomplete, neither a complete target census nor exact attempted-check cost is established.'},'files':files,'limits':['Syntactic reported sites, not unique verified bugs.','SAT needs review; UNSAT is local to path and suppression assumptions.','All69jobs are required for a complete primary; no survivor mean.','Offline replay, not measured adaptive speedup.']}

if __name__=='__main__':
 import sys
 out=Path(sys.argv[1]);p=out/'analysis.json';assert not p.exists();ledger=json.loads((out/'ledger.json').read_text());assert ledger['state']=='terminal';p.write_text(json.dumps(analyze(ledger),indent=2)+'\n')
