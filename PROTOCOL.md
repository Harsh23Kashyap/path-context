# Path Context — prospective released-regression context audit

Freeze after original-tool and driver fixture checks, before any scientific regression file is executed. Preserve STUDY_DESIGN_DRAFT.md and its pre-outcome correction: vary static block bound, not symbolic pathLength, which is a heap-allocation parameter in the released source.

## Source and established scope

Full 19-page Sys/USENIX2020 paper, references and eleven figures were read. Pinned released source is PLSysSec/sys d28277b592dab6c28a649caa3fa78c364012945b; the paper Figure11's historical26d7c7af could not be acquired through the commit API, so no exact original environment/figure reproduction is claimed. The paper already studies bound variation. Our extension is a complete released uninitialized-regression census, explicit candidate outcomes and a fixed offline escalation-review policy, not a new symbolic executor or new vulnerability discovery.

Original CLI and observation-driver authored checks passed in cloud run49706112024attempt2. Five valid fixtures each passed bounds6/12/24, including explicit UNSAT and a known nine-block chain missed at6and activated at12/24. Malformed IR failed explicitly. This known authored limitation informed validation, so the policy is not presented as a blind discovery of all failure modes. The 23 actual regression outcomes remain unobserved. Earlier build failures, including signed-Hackage mismatch, remain preserved; verification was not disabled.

## Workload and immutable settings

All23 files under test/Bugs/Uninit at the pinned source, sorted/hashes in WORKLOAD.json:13 released bug-regression files and10 released false-report examples. Labels describe source file provenance, not every possible finding's truth or uniqueness. Do not call SAT on a False file a proven new false positive or SAT on a Bug file a newly found real bug. No files, functions, branches or hard outcomes may be dropped after execution.

Run all three fixed static block bounds6,12,24 on all23files:69jobs. Fix loop bound2, source symbolic pathLength5, source solver budget20seconds, array bound200 and checker suppression semantics. Source configuration differs from the paper’s described bounds/timeouts; preserve that difference. Keep all28 checker/symbolic source files byte-identical; existing Lib.hs/Static.Check.hs hooks only record unexpected exceptions then rethrow, leaving intentional ThreadKilled unchanged.

Run serially, lexicographic file then bounds6/12/24. Each job has a180second outer wall guard, including startup; a driver candidate has120second outer guard with original20second solver budget. Haskell RTS uses2threads and3Gheap cap, fixed before execution. Resource failures are inconclusive, not negatives. On whole-job timeout, terminate only that owned process group, record its raw outputs/status, then continue remaining registered jobs once. No retry, cached fallback, smaller prefix or parameter change. Total worst-case guarded research time is207minutes plus cleanup; workflow budget330minutes includes build/preflight. If infrastructure kills the workflow, retain the partial ledger and mark incomplete; do not restart finished jobs under a different setup.

## Observations and site identity

Preserve raw stdout/stderr, start/static/candidate/result/terminal events, return code, whole-job timeout flag, elapsed walltime and SHA-256 hashes. Per candidate keep full path, file, function, instruction index, variable/type, SAT/UNSAT/solver_failed/exception/driver_timeout and timing. A zero CLI return code alone is never successful enumeration. Parse failures, unexpected worker errors, missing result IDs or absent terminal events make the job incomplete.

A report site is the tuple(source-relative file, exact printed function, last path block, zero-based instruction index within that block). Source Static.Check invokes the checker on zip[0..]block instructions; CheckerState extends paths in forward order. Paths with the same final instruction collapse only for the registered site-level endpoint. Preserve original paths and variable/type details separately. This is a syntactic projection, not unique root causes or vulnerabilities. No fuzzy name/site matching across bounds after outcomes.

## Fixed offline escalation

Start with bound6. Advance to12 if the run is incomplete/unresolved, or if any static candidate lacks a SAT result. Apply that same rule once at12 to decide whether to use24. Empty, completed candidate enumeration stops, even though the known authored long chain demonstrates why this can miss later reports. All-SAT completed enumeration also stops. The policy uses no future-bound outcome to decide; all fixed arms are executed independently for comparison.

Replay cost includes the candidate attempts at EVERY visited stage, including repeated earlier checks. Candidate events count attempts; a missing/partial event stream yields only an observed lower bound. Compare with bound6and always-bound24 controls. This is an offline review policy, not measured adaptive execution or speedup. Walltime is descriptive and resource-censored, not a primary performance claim.

## Registered joint primary and completeness gate

The primary is the pair: total long-bound reported sites lost by replay, and total attempted-check difference replay minus always24, summed over ALL23files. For each file, targets are its unique bound24SAT sites; replay findings are the union of SAT sites from visited bounds. Retained/target counts and ratios are secondary, with a zero target denominator explicitly undefined.

A complete primary requires all69jobs driver_completed and fully_resolved (every candidate result SAT or UNSAT). Otherwise mark the joint primary INCOMPLETE, report the full69-job table and observed site/cost counts as partial lower-bound diagnostics, never a survivor average or completed gain. Exact row/site/check counts are a conditional census, not a population confidence interval. No resampling of hand-picked regressions or treating file labels as independent real bug counts.

Show every per-file bound, source-label group, unexpected extra report, unresolved reason and replay stage/cost, including cases where replay costs more or loses sites. Report raw path-specific SAT/UNSAT separately from site unions. Any additional source explanation is post-run review, not retroactive protocol tuning.

## Verification and application

Before corpus execution, parser/escalation/site-key fixtures must include zero-candidate stop, UNSAT escalation, incomplete escalation, all-SAT stop,9blockmiss, same-site/different-path collapse, missing result, worker failure, nonzero return and malformed JSON. Independent saved-output verification reparses raw event lines without importing the runner parser, checks hashes/coverage and reaggregates site/cost identities. Preserve first outputs and first failures. Freeze implementation, workload and analysis before running once.

Application: source-bound report/path review, fixed-bound comparison, explicit skipped-call/unsupported-IR assumptions and local memo export. SAT needs review; UNSAT is path/assumption-specific; no report does not mean safe. No offensive execution, current-product vulnerability claim, outreach or Gmail. GPL2source attribution is retained. No website result is complete until all terminal evidence and release/native checks are recorded.
