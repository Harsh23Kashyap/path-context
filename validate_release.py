"""Bind all23files/69jobs/candidates to first terminal artifacts."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parent
read=lambda n:json.loads((R/n).read_text())
for n,h in read('SCIENCE_SEALS.json')['files'].items():assert hashlib.sha256((R/n).read_bytes()).hexdigest()==h,n
base='qa/first-study/path-context-first-study/first-results/';a=read(base+'analysis.json');l=read(base+'ledger.json');w=read('WORKLOAD.json');e=read('site/evidence.json');assert e['primary_state']==a['primary_state']=='incomplete' and e['primary'] is None and e['observed_diagnostics']==a['observed_diagnostics'];seen=set();jobs=events=0
for m in e['files']:
 p=R/'site'/m['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==m['sha256'];v=json.loads(p.read_text());i=m['number'];assert i not in seen;seen.add(i);assert v['analysis']==a['files'][i] and v['source']==w['files'][i];assert v['jobs']==[j for j in l['jobs'] if j['path']==v['analysis']['path']];assert len(v['jobs'])==3;assert m['complete']==v['analysis']['complete_all_bounds'];assert m['observed_lost']==v['analysis']['lost_long_sites'];assert m['replay_route']==v['analysis']['visited_bounds'];jobs+=len(v['jobs']);events+=sum(j['observation']['candidate_count'] for j in v['jobs'])
assert len(seen)==23 and jobs==69 and events==8832;assert e['fully_resolved_jobs']==57
assert json.loads((R/'site/integrity.js').read_text().removeprefix('export const evidenceHash=').strip().removesuffix(';'))==hashlib.sha256((R/'site/evidence.json').read_bytes()).hexdigest()
print(json.dumps({'passed':True,'scientific_seals':304,'files':23,'jobs':69,'candidate_records':8832,'strict_primary_preserved_incomplete':True}))
