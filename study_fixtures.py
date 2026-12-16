"""Exercise complete/incomplete replay gates using authored event streams only."""
from pathlib import Path
import hashlib,json,tempfile
from analysis import analyze
from parse_driver import parse
from verify_study import check
R=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as directory:
 out=Path(directory);files=[{'path':f'test/Bugs/Uninit/authored{i:02d}.ll','source_label':'authored_fixture'} for i in range(23)];ledger={'state':'terminal','workload':{'files':files},'jobs':[]}
 for i,item in enumerate(files):
  for bound in [6,12,24]:
   path=item['path'];events=[{'event':'start','file':'/fixture/'+path,'static_block_bound':bound,'symbolic_path_length':5}];states=['sat']
   if i==1 and bound==6:states=[]
   if i==2:states=['unsat']
   if i==3:states=['sat','sat']
   if i==4:states=['sat','unsat']
   events.append({'event':'static_finished','candidates':len(states)})
   for k,state in enumerate(states):
    events.append({'event':'candidate','candidate_id':k,'file':'/fixture/'+path,'function':'example','instruction_index':1,'variable':'x','variable_type':'i32*','path':['entry' if k==0 else 'other','end']});events.append({'event':'result','candidate_id':k,'state':state,'detail':'','elapsed_ns':0})
   events.append({'event':'terminal','candidates':len(states)})
   text='\n'.join('PATH_CONTEXT_JSON\t'+json.dumps(e) for e in events)+'\n';prefix=f'{i:02d}-b{bound}';stdout=out/f'{prefix}.stdout';stderr=out/f'{prefix}.stderr';stdout.write_text(text);stderr.write_text('');ledger['jobs'].append({'path':path,'bound':bound,'whole_job_timeout':False,'returncode':0,'observation':parse(text,0),'raw':{stdout.name:hashlib.sha256(stdout.read_bytes()).hexdigest(),stderr.name:hashlib.sha256(stderr.read_bytes()).hexdigest()}})
 def save():
  (out/'ledger.json').write_text(json.dumps(ledger));(out/'terminal.json').write_text(json.dumps({'state':'all69_attempts_terminal','ledger_sha256':hashlib.sha256((out/'ledger.json').read_bytes()).hexdigest()}));a=analyze(ledger);(out/'analysis.json').write_text(json.dumps(a));return a
 a=save();assert a['primary_state']=='complete' and a['primary']=={'long_sites_lost':1,'attempt_difference_replay_minus_always24':5};assert a['files'][1]['visited_bounds']==[6] and a['files'][2]['visited_bounds']==[6,12,24] and a['files'][3]['long_reported_sites']==1;assert check(out)['passed']
 # One unresolved solver result invalidates the full primary, not just that file.
 job=ledger['jobs'][-1];n=next(n for n in job['raw'] if n.endswith('.stdout'));p=out/n;text=p.read_text().replace('"state": "sat"','"state": "solver_failed"');p.write_text(text);job['raw'][n]=hashlib.sha256(p.read_bytes()).hexdigest();job['observation']=parse(text,0);a=save();assert a['primary_state']=='incomplete' and a['primary'] is None;assert check(out)['passed']
 # Alter raw arithmetic and rehash it, without changing the saved observation.
 p.write_text(text.replace('"state": "solver_failed"','"state": "unsat"'));job['raw'][n]=hashlib.sha256(p.read_bytes()).hexdigest();save()
 try:check(out)
 except AssertionError:pass
 else:raise AssertionError('Rehashed raw-outcome change was accepted')
# Parser boundary cases do not claim successful negative checks.
assert not parse('',0)['driver_completed']
assert not parse('PATH_CONTEXT_EXECUTION_ERROR\tfixture\n',0)['fully_resolved']
try:parse('PATH_CONTEXT_JSON\t{bad json}\n',0)
except json.JSONDecodeError:pass
else:raise AssertionError('Malformed JSON was silently accepted')
result={'passed':True,'authored_jobs':69,'authored_files':23,'known_complete_primary_lost1_costplus5_checked':True,'zero_candidate_stop_and_long_chain_loss_checked':True,'same_site_different_path_collapsed':True,'one_unresolved_job_invalidates_full_primary':True,'rehashed_raw_outcome_tamper_rejected':True,'missing_worker_and_malformed_events_checked':True,'released_scientific_inputs_executed':False}
(R/'qa/study-fixtures.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
