"""Add observation hooks and a driver; checker semantics remain byte-identical."""
from pathlib import Path
import hashlib,json,shutil,subprocess
R=Path(__file__).resolve().parent
source=R/'upstream'
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=source,text=True).strip()=='d28277b592dab6c28a649caa3fa78c364012945b'
protected={str(p.relative_to(source)):hashlib.sha256(p.read_bytes()).hexdigest() for folder in ['src/Checkers','src/Symex'] for p in (source/folder).rglob('*.hs')}
p=source/'package.yaml';text=p.read_text();assert '\ntests:\n' in text
entry='''
  path-context:
    main: StudyDriver.hs
    source-dirs: measurement
    ghc-options:
    - -threaded
    - -rtsopts
    dependencies:
    - adverse
    - containers
    - llvm-hs
    - llvm-hs-pure

'''
p.write_text(text.replace('\ntests:\n',entry+'tests:\n',1));(source/'measurement').mkdir();shutil.copyfile(R/'StudyDriver.hs',source/'measurement/StudyDriver.hs')
# Report exceptions before their worker exits. ThreadKilled is the original
# checker's intentional path termination and must not become a failure report.
helper='''
recordUnexpected :: E.SomeException -> IO ()
recordUnexpected exception = case E.fromException exception of
  Just E.ThreadKilled -> return ()
  _ -> putStrLn ("PATH_CONTEXT_EXECUTION_ERROR\\t" ++ show exception)

'''
p=source/'src/Lib.hs';text=p.read_text();old='            staticCheckFunctionAsync resultQueue fileGroup path modInfo defn ckConfig';assert old in text
text=text.replace(old,'            E.catch (staticCheckFunctionAsync resultQueue fileGroup path modInfo defn ckConfig) (\\exception -> recordUnexpected exception >> E.throwIO (exception :: E.SomeException))')
assert 'printHandler = print' in text;text=text.replace('printHandler = print','printHandler exception = recordUnexpected exception >> print exception\n'+helper);p.write_text(text)
p=source/'src/Static/Check.hs';text=p.read_text();text=text.replace('import           Control.Concurrent.STM.TQueue','import qualified Control.Exception as E\nimport           Control.Concurrent.STM.TQueue',1)
old='  void $ liftIO $ forkIO (curTGroup s0) $ evalChecker act s0';assert old in text
text=text.replace(old,'  void $ liftIO $ forkIO (curTGroup s0) $ E.catch (evalChecker act s0) (\\exception -> recordUnexpected exception >> E.throwIO (exception :: E.SomeException))')
text+='\n'+helper;p.write_text(text)
for name,digest in protected.items():assert hashlib.sha256((source/name).read_bytes()).hexdigest()==digest,name
out=R/'platform-evidence';out.mkdir(exist_ok=True)
(out/'instrumentation-receipt.json').write_text(json.dumps({'source_head':'d28277b592dab6c28a649caa3fa78c364012945b','protected_checker_and_symbolic_files':protected,'changed_library_files':['src/Lib.hs','src/Static/Check.hs'],'change_scope':'Observation hooks before unexpected worker exceptions rethrow; intentionalThreadKilled unchanged; allcheckerpredicatesandshadowsemantics unchanged'},indent=2)+'\n')
(out/'instrumentation.patch').write_text(subprocess.check_output(['git','diff','--','src/Lib.hs','src/Static/Check.hs','package.yaml'],cwd=source,text=True))
print('Driver and exception observation hooks installed; protected checker/symbolic files unchanged')
