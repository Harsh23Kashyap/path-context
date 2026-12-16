"""Reparse original event streams and independently check all replay identities."""
from pathlib import Path
import hashlib,json,sys

def decode(text,rc):
 events=[json.loads(line.split('\t',1)[1]) for line in text.splitlines() if line.startswith('PATH_CONTEXT_JSON\t')];execution_errors=[line.split('\t',1)[1] for line in text.splitlines() if line.startswith('PATH_CONTEXT_EXECUTION_ERROR\t')];groups={name:[e for e in events if e['event']==name] for name in ['start','static_finished','candidate','result','terminal','driver_failure']};candidates={e['candidate_id']:e for e in groups['candidate']};results={e['candidate_id']:e for e in groups['result']}
 assert len(candidates)==len(groups['candidate']) and len(results)==len(groups['result']) and not(set(results)-set(candidates))
 assert set(candidates)==set(range(len(candidates)))
 allowed=['sat','unsat','solver_failed','exception','driver_timeout'];assert all(e['state'] in allowed for e in results.values())
 completed=rc==0 and all(len(groups[name])==1 for name in ['start','static_finished','terminal']) and not execution_errors and not groups['driver_failure'] and set(candidates)==set(results) and len(candidates)==groups['terminal'][0]['candidates']==groups['static_finished'][0]['candidates']
 return {'completed':completed,'resolved':completed and all(r['state'] in ['sat','unsat'] for r in results.values()),'counts':{state:sum(e['state']==state for e in results.values()) for state in allowed},'candidates':candidates,'results':results,'groups':groups,'errors':execution_errors}

def check(out):
 terminal=json.loads((out/'terminal.json').read_text());assert terminal['state']=='all69_attempts_terminal';assert hashlib.sha256((out/'ledger.json').read_bytes()).hexdigest()==terminal['ledger_sha256'];ledger=json.loads((out/'ledger.json').read_text());assert ledger['state']=='terminal';workload=ledger['workload'];lookup={(j['path'],j['bound']):j for j in ledger['jobs']};assert len(lookup)==len(ledger['jobs'])==69;assert set(lookup)=={(f['path'],b) for f in workload['files'] for b in [6,12,24]};parsed={}
 for key,job in lookup.items():
  for n,h in job['raw'].items():assert hashlib.sha256((out/n).read_bytes()).hexdigest()==h,n
  stdout=next(n for n in job['raw'] if n.endswith('.stdout'));text=(out/stdout).read_text();actual=decode(text,job['returncode']);expected=job['observation'];assert actual['completed']==expected['driver_completed'] and actual['resolved']==expected['fully_resolved'] and actual['counts']==expected['counts'];assert len(actual['candidates'])==expected['candidate_count'];assert len(actual['results'])==expected['result_count'];assert actual['errors']==expected['execution_errors']
  assert [{'candidate':c,'result':actual['results'].get(i)} for i,c in sorted(actual['candidates'].items())]==expected['candidates']
  if actual['groups']['start']:
   start=actual['groups']['start'][0];assert start['static_block_bound']==key[1] and start['symbolic_path_length']==5 and start['file'].endswith('/'+key[0])
  parsed[key]=actual
 analysis=json.loads((out/'analysis.json').read_text());assert len(analysis['files'])==23;lost_total=0;difference_total=0;all_complete=True
 def findings(key):
  o=parsed[key];return {(key[0],c['function'],c['path'][-1] if c['path'] else '<missing-block>',c['instruction_index']) for i,c in o['candidates'].items() if o['results'].get(i,{}).get('state')=='sat'}
 def needs_more(key):
  o=parsed[key];return not o['completed'] or not o['resolved'] or any(o['results'].get(i,{}).get('state')!='sat' for i in o['candidates'])
 for item,row in zip(workload['files'],analysis['files']):
  path=item['path'];assert row['path']==path;visited=[6]
  for bound in [6,12]:
   if bound in visited and needs_more((path,bound)):visited.append(12 if bound==6 else 24)
  target=findings((path,24));reported=set()
  for b in visited:reported|=findings((path,b))
  cost=sum(len(parsed[path,b]['candidates']) for b in visited);baseline=len(parsed[path,24]['candidates']);complete=all(parsed[path,b]['completed'] and parsed[path,b]['resolved'] for b in [6,12,24]);all_complete&=complete
  assert row['visited_bounds']==visited and row['long_reported_sites']==len(target) and row['retained_long_sites']==len(target&reported) and row['lost_long_sites']==len(target-reported)
  assert row['target_sites']==[list(s) for s in sorted(target)] and row['lost_sites']==[list(s) for s in sorted(target-reported)]
  assert row['replay_candidate_attempts']==cost and row['always24_candidate_attempts']==baseline and row['attempt_difference']==cost-baseline and row['complete_all_bounds']==complete
  lost_total+=len(target-reported);difference_total+=cost-baseline
 assert analysis['primary_state']==('complete' if all_complete else 'incomplete')
 assert analysis['primary']==({'long_sites_lost':lost_total,'attempt_difference_replay_minus_always24':difference_total} if all_complete else None)
 return {'passed':True,'all69_jobs_reparsed':True,'all23_site_replay_cost_identities_checked':True,'primary_completeness_gate_checked':True,'parser_or_analysis_imported':False,'source_execution_not_rerun':True}

if __name__=='__main__':
 out=Path(sys.argv[1]);receipt=check(out);p=out/'independent-validation.json';assert not p.exists();p.write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
