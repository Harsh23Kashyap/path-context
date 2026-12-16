# Path Context

Work in progress: a study of checking bounds and skipped-code assumptions in [Sys](https://www.usenix.org/conference/usenixsecurity20/presentation/brown), by Fraser Brown, Deian Stefan and Dawson Engler (USENIX Security 2020).

The first workflow only checks whether the released tool can be built and started in a pinned Linux environment. It does not run the paper regression corpus, reproduce browser-wide results or establish any improvement. There is no deployed application yet.

The proposed application will help reviewers distinguish a reported bug, a rejected candidate and an inconclusive check. Its research protocol and workload will be frozen before measurements. Full paper text and all eleven numbered figures were reviewed; relevant checker and configuration sources were inspected, with remaining coverage recorded separately.

Upstream source: [PLSysSec/sys](https://github.com/PLSysSec/sys/tree/d28277b592dab6c28a649caa3fa78c364012945b), GPL-2.0. The workflow downloads upstream code and retains its license. It does not distribute a modified checker or claim to reproduce the paper's unavailable `26d7c7af` revision. The released defaults differ from some printed paper settings; those differences will remain explicit.

Independent work by Harsh Kashyap. No affiliation or endorsement implied.

The first compatibility attempt (`49699998819`) stopped before compilation because Bullseye security packages had moved off the live Debian mirror. Its failed log is retained. The follow-up uses Debian's official archive, with package signature verification retained. The source pin, solver pin and authored fixture remain unchanged.

The second attempt (`49700360425`) built and installed the pinned solver, then stopped when Stack's obsolete S3 mirror returned a non-JSON root document. The next environment correction selects the official Hackage server and its published current root keys, retaining signature and expiry checks. No source, checker, fixture or scientific data changes.

The third attempt (`49700715748`) verified the official package index and installed GHC 8.6.5, then stopped at the obsolete `casa.fpcomplete.com` cache hostname. Its artifact is retained. The next correction selects Stack's documented replacement `casa.stackage.org` and puts the installed LLVM 9 tools on PATH. No research corpus has been executed.

The measurement driver and authored parity fixtures are prepared but have not passed compilation or runtime checks yet. They distinguish a completed driver from fully resolved solver outcomes. The instrumented library adds exception observations; all checker and symbolic modules are hash-protected. Its GPL-2.0 source and modification script are included. No released regression input is executed by the compatibility workflow.

The fourth attempt (`49701305805`) reached Haskell dependency compilation, then stopped because the Boolector binding did not search the solver's installed `/usr/local/include/boolector` and `/usr/local/lib` paths. The next attempt supplies those explicit build paths. Its workflow also includes the prepared authored driver-parity checks after original-tool startup; it still does not run the research corpus.

Platform run 49702681174 attempt 2 built and started the original Sys executable, then stopped before compiling the observation driver: `path-context` was interpreted as a package rather than an executable target. The next platform check uses `adverse:exe:path-context`. No research corpus outcome was produced.
