"""Execute every frozen file/bound once, preserving failures and raw output."""
from pathlib import Path
import hashlib,json,os,signal,subprocess,sys,time,traceback
from parse_driver import parse
R=Path(__file__).resolve().parent

def main(out):
 out.mkdir(exist_ok=False)
 freeze=json.loads((R/'FREEZE.json').read_text())
 for n,h in freeze['files'].items():assert hashlib.sha256((R/n).read_bytes()).hexdigest()==h,n
 workload=json.loads((R/'WORKLOAD.json').read_text());source=R/'upstream';head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=source,text=True).strip();assert head==workload['upstream_head']
 for n,h in json.loads((R/'UPSTREAM_IMPLEMENTATION.json').read_text())['protected_checker_and_symbolic_files'].items():assert hashlib.sha256((source/n).read_bytes()).hexdigest()==h,n
 for item in workload['files']:assert hashlib.sha256((source/item['path']).read_bytes()).hexdigest()==item['sha256'],item['path']
 ledger={'state':'collecting','workload':workload,'started_utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'jobs':[]}
 (out/'ledger.json').write_text(json.dumps(ledger,indent=2)+'\n')
 for index,item in enumerate(workload['files']):
  for bound in workload['static_bounds']:
   prefix=f'{index:02d}-b{bound}';stdout=out/f'{prefix}.stdout';stderr=out/f'{prefix}.stderr';began=time.monotonic();timed_out=False;failure=None
   command=['stack','exec','path-context','--',str(source/item['path']),str(bound),'+RTS','-N2','-M3G','-RTS']
   with stdout.open('xb') as so,stderr.open('xb') as se:
    try:
     process=subprocess.Popen(command,cwd=source,stdout=so,stderr=se,start_new_session=True)
     try:rc=process.wait(timeout=180)
     except subprocess.TimeoutExpired:
      timed_out=True
      try:os.killpg(process.pid,signal.SIGTERM)
      except ProcessLookupError:pass
      try:rc=process.wait(timeout=10)
      except subprocess.TimeoutExpired:
       try:os.killpg(process.pid,signal.SIGKILL)
       except ProcessLookupError:pass
       rc=process.wait(timeout=10)
    except Exception as error:rc=127;failure=repr(error)
   elapsed=time.monotonic()-began
   try:observation=parse(stdout.read_text(),rc)
   except Exception as error:
    observation=parse('',127);failure=(failure or '')+'; parser failure: '+repr(error)
   job={'path':item['path'],'source_label':item['source_label'],'bound':bound,'command':command,'returncode':rc,'whole_job_timeout':timed_out,'runner_error':failure,'wall_seconds':elapsed,'observation':observation,'raw':{stdout.name:hashlib.sha256(stdout.read_bytes()).hexdigest(),stderr.name:hashlib.sha256(stderr.read_bytes()).hexdigest()}}
   ledger['jobs'].append(job);(out/f'{prefix}.json').write_text(json.dumps(job,indent=2)+'\n');(out/'ledger.json').write_text(json.dumps(ledger,indent=2)+'\n');print(json.dumps({'event':'job_terminal','index':index,'bound':bound,'registered_jobs_terminal':len(ledger['jobs'])}),flush=True)
 assert len(ledger['jobs'])==69
 ledger['state']='terminal';ledger['finished_utc']=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime());(out/'ledger.json').write_text(json.dumps(ledger,indent=2)+'\n')
 (out/'terminal.json').write_text(json.dumps({'state':'all69_attempts_terminal','ledger_sha256':hashlib.sha256((out/'ledger.json').read_bytes()).hexdigest(),'complete_primary_not_inferred':True},indent=2)+'\n')

if __name__=='__main__':
 out=Path(sys.argv[1])
 try:main(out)
 except Exception:
  if out.exists() and not (out/'FIRST_FAILURE.txt').exists():(out/'FIRST_FAILURE.txt').write_text(traceback.format_exc())
  raise
