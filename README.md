# Path Context

A bounded-context audit of Sys, with a saved-check review queue that keeps unknown outcomes explicit.

[Interactive review](https://harsh23kashyap.github.io/path-context/) · [Frozen protocol](PROTOCOL.md) · [Findings](FINDINGS.md) · [Reading ledger](SOURCE_READING.json)

**The registered primary is incomplete.** All 69 file-bound jobs were attempted, but only 57 fully resolved, and 17 of 23 files completed at every bound. Five jobs hit the whole-job time cap. Workflow success means collection and analysis finished; it does not turn unresolved checks into complete results.

Observed diagnostics contain 28 long-bound site projections, 27 retained by the registered replay and one lost. The saved candidate-event counts are 5,405 for replay versus 8,473 for always-24. Under unresolved jobs these are partial diagnostics, not complete vulnerability recall, exact total solver cost or a runtime speedup. No survivor average replaces the null primary, and no failed scientific job was retuned or rerun.

## Source and extension

Brown, Stefan and Engler, [Sys: A Static/Symbolic Tool for Finding Good Bugs in Good (Browser) Code](https://www.usenix.org/conference/usenixsecurity20/presentation/brown), USENIX Security 2020. [Pinned public source](https://github.com/PLSysSec/sys/tree/d28277b592dab6c28a649caa3fa78c364012945b), GPL-2.0. This differs from the unavailable historical commit used by the paper figure; no exact paper reproduction or new bug discovery is claimed.

The prospective study varies only static reverse-block bounds 6/12/24. The symbolic heap-bound parameter remains 5, the source solver limit 20 seconds and array bound 200. All 28 protected checker/symbolic files remained unchanged. Two library observation hooks record unexpected failures before rethrowing them; intentional cancellation semantics stay unchanged. Platform parity checked authored initialized/uninitialized/infeasible/skipped-call/long-chain fixtures before any regression run. The known short-bound zero-candidate miss remains a registered limitation.

The replay starts at 6 and advances on incomplete checks or any candidate without a SAT report. It is an offline policy over saved runs, not a new trained checker. Costs include all visited arms. The long-bound observed loss is visible rather than replaced with a favorable policy.

## The application

Review all 23 released files, 69 jobs and 8,832 saved candidate records. Filter incomplete files or the observed lost-site case; inspect every static bound, candidate outcome, full path, result and raw-evidence hashes. A SAT report is not an independently confirmed vulnerability; UNSAT rejects only that candidate/path. Missing results remain unknown. File labels describe released provenance, not per-site ground truth.

Notes stay local. JSON and Markdown exports include the selected file/candidate, all three bound summaries, the null primary, limitations and source hashes. The browser runs no solver or LLVM input. Runtime data are derived observations; source code/modifications retain GPL-2.0 attribution, and paper figures are not redistributed.

## Recheck the saved run

Python 3.12+ standard library and Node for JavaScript syntax. No model API, GPU or Docker build is needed to inspect saved evidence.

```sh
python3 validate_release.py
python3 -c "from pathlib import Path; from verify_study import check; print(check(Path('qa/first-study/path-context-first-study/first-results')))"
node --check site/app.js
python3 scripts/build_site.py
python3 -m http.server 4721 --directory site
```

Both cloud and separate local independent validators reparse all 69 raw outputs, check all 23 site/replay/cost identities and enforce the failed completeness gate without importing the runner parser or analysis. The release validator checks 304 scientific seals and binds every projected file/job/candidate to the first output. Pages checks saved evidence; it does not rerun the scientific workload.

The original prospective public freeze is bfb86e58d9890a965dfcf6fbdbf8004ad1534d19, preceding workflow 49716775337. `SOURCE_READING.json` retains early “not run / not frozen” intake fields alongside the complete paper/source reading ledger; those are historical. PROTOCOL.md, first outputs and FINDINGS.md describe the actual terminal study. Original platform failures and environment-only corrections remain in PLATFORM_HISTORY.md and repository history. No security verification was disabled to force a result.

Native checks cover the actual lost-site/unknown candidate, empty filters, invalid indices, notes Undo, actual export readback, responsive and large-text repairs, evidence recovery and editor Cancel/rebind. Spoken screen reader, real devices/full browser zoom, OS reduced motion, denied storage, complete contrast and performance audits remain manual gaps. No scores are invented. No outreach is sent.
