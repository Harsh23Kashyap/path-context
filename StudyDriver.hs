{-# LANGUAGE ScopedTypeVariables #-}
-- GPL-2.0: a measurement driver around the released Sys library.
-- It changes no checker predicates or symbolic suppression semantics.
module Main where
import Checkers.UninitStatic (UninitBug(..))
import Checkers.StaticConfigs.CheckerConfigs (uninitConfig)
import Static.CheckerConfigDef (CheckerConfig(..))
import Lib (checkFiles,doUninitCheck)
import Symex.Symex (SolverResult(..))
import LLVM.Context (withContext)
import InternalIR.ModuleInfo (getModuleInfoFromFile,modAST)
import qualified Data.Set as S
import Control.Exception
import Control.Monad (forM_,when)
import Data.Char (ord)
import Data.List (intercalate)
import Numeric (showHex)
import System.Environment (getArgs)
import System.Exit (exitFailure)
import System.IO (hFlush,stdout,BufferMode(..),hSetBuffering)
import System.Timeout (timeout)
import GHC.Clock (getMonotonicTimeNSec)

quoted :: String -> String
quoted value = "\"" ++ concatMap escape value ++ "\""
  where escape '\\' = "\\\\"
        escape '"' = "\\\""
        escape c | ord c < 32 = let h=showHex (ord c) "" in "\\u" ++ replicate (4-length h) '0' ++ h
                 | otherwise = [c]
object :: [(String,String)] -> String
object xs = "{" ++ intercalate "," [quoted k ++ ":" ++ v | (k,v)<-xs] ++ "}"
emit :: [(String,String)] -> IO ()
emit fields = putStrLn ("PATH_CONTEXT_JSON\t" ++ object fields) >> hFlush stdout

main :: IO ()
main = do
 hSetBuffering stdout LineBuffering
 arguments<-getArgs
 case arguments of
  [file,boundText] -> run file (read boundText) `catch` \(error::SomeException) -> do
    emit [("event",quoted "driver_failure"),("error",quoted $ displayException error)]
    exitFailure
  _ -> error "Usage: path-context FILE STATIC_BLOCK_BOUND"

run :: FilePath -> Int -> IO ()
run file bound = do
 when (bound `notElem` [6,12,24]) $ error "Unregistered block bound"
 emit [("event",quoted "start"),("file",quoted file),("static_block_bound",show bound),("symbolic_path_length",show (5::Int))]
 -- Force parsing before the library's error-printing wrapper can hide it.
 _ <- withContext $ \context -> do
   info<-getModuleInfoFromFile context file
   evaluate (length $ show $ modAST info)
 started<-getMonotonicTimeNSec
 candidates<-checkFiles (uninitConfig {cfgBlockBound=bound}) file [".ll",".ll-O2_p",".ll-Os_p"]
 staticEnded<-getMonotonicTimeNSec
 emit [("event",quoted "static_finished"),("candidates",show $ S.size candidates),("elapsed_ns",show $ staticEnded-started)]
 forM_ (zip [0::Int ..] $ S.toList candidates) $ \(identifier,bug@(UninitBug index path _ function _ variable ty)) -> do
   emit [("event",quoted "candidate"),("candidate_id",show identifier),("file",quoted file),("function",quoted $ show function),("instruction_index",show index),("variable",quoted $ show variable),("variable_type",quoted $ show ty),("path","[" ++ intercalate "," (map (quoted . show) path) ++ "]")]
   began<-getMonotonicTimeNSec
   answer<-try (timeout (120*1000000) $ doUninitCheck bug) :: IO (Either SomeException (Maybe SolverResult))
   ended<-getMonotonicTimeNSec
   let (state,detail)=case answer of
         Left error -> ("exception",displayException error)
         Right Nothing -> ("driver_timeout","120-second outer guard; source solver budget remains20seconds")
         Right (Just (SolverSat _)) -> ("sat","")
         Right (Just SolverUnsat) -> ("unsat","")
         Right (Just (SolverFailed reason)) -> ("solver_failed",reason)
   emit [("event",quoted "result"),("candidate_id",show identifier),("state",quoted state),("detail",quoted detail),("elapsed_ns",show $ ended-began)]
 emit [("event",quoted "terminal"),("candidates",show $ S.size candidates)]
