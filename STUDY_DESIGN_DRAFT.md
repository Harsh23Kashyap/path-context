# Path Context — study design draft

This is not frozen or executed. Complete the original-tool build and instrumented-result preflight before freezing. No research outcomes have been collected.

## Source and scope

Read the full 19-physical-page USENIX 2020 Sys PDF, including its cover, references and all eleven numbered figures. Use the released source at d28277b592dab6c28a649caa3fa78c364012945b. The paper's Figure 11 names 26d7c7af, which is not available through the current repository commit API. Do not claim an exact historical environment or full browser reproduction. The paper used a 96-thread, 1 TiB machine; this study uses released isolated LLVM regression files on ordinary cloud runners.

The released uninitialized-memory static configuration has block bound 6 and loop bound 2, while its symbolic configuration has pathLength 5 and timeout 20 seconds. The paper describes other settings, including a five-block uninitialized-memory bound and five-minute solver timeout. Preserve both facts rather than silently equating them. Source exceptions may be printed while the CLI returns zero, and the normal printer displays only SAT findings. Therefore CLI success and no printed bug cannot prove a completed negative check.

## Question and substantive follow-up

The paper varied bounds on one library. Extend that analysis across every released uninitialized-memory regression file, including the released false-report examples, while preserving candidate-level SAT, UNSAT and failure outcomes. Can a prospectively fixed escalation policy retain the long-window findings with fewer attempted symbolic checks? Which findings change with context, and which are blocked by skipped calls or unsupported IR?

This is an empirical bounded-checking and review-policy extension. It is not a new symbolic execution algorithm, an exhaustive verifier or a claim of newly discovered browser vulnerabilities. An extra SAT report is not automatically a new true bug.

## Proposed workload and comparisons

Inventory and hash all files under test/Bugs/Uninit. The current inventory has thirteen bug-regression files and ten files in False/Chrome or False/Firefox. Confirm all paths, labels and source provenance before freezing. Labels describe the released regression file, not every possible instruction or finding in that file. Multiple root causes may coexist; do not turn file counts into unique bug counts. Freeze all files, including difficult ones; do not drop files after failures.

Run the original uninitialized-memory checker with three explicitly registered static block bounds: 6, 12 and 24. Keep loop bound 2, source suppression semantics, solver timeout 20 seconds, array bound 200, symbolic config pathLength 5 and all other defaults fixed. Source tracing shows that pathLength is passed to getHeapBound through PathInfo; it is not a separate truncation of the executed instruction list. Varying it would confound memory allocation spacing with code context. This was corrected during design, before any scientific execution. No source target or compiler-optimization changes. Use existing released LLVM rather than recompiling a different source version.

Add an instrumentation-only driver that records every static candidate and final solver outcome, including errors and timeouts. It must not change the checker predicates or suppressions. Prove the default driver's SAT findings match the unmodified CLI on authored known-value fixtures before running scientific regression inputs. Preserve parse errors and unsupported operations as inconclusive. Save full output before aggregate inspection.

The proposed fixed escalation rule starts at static bound 6, advances to static bound 12 if there are unresolved symbolic outcomes or static candidates without a SAT finding, and uses the same rule once more at static bound 24. This is an offline replay from independently executed fixed arms. It is not a measured live adaptive runtime or an outcome-tuned policy. Count all attempted checks needed by the replay, including earlier stages. The long-window run and the default run are both controls.

Primary candidate endpoint: paired per-file number of long-window SAT sites retained by the replay and total attempted symbolic checks, with unresolved cases and extra reports on released false-report files shown separately. Exact report identity must include file, function, site and path; path identity across bounds may differ, so define the site-level projection prospectively. Do not label a candidate mismatch as a lost bug without reviewing its provenance. Final endpoint and eligibility rules must be frozen before execution, not selected after outcomes. Record all three arms on all files regardless of whether the replay would stop early.

## Application

A compact review desk will show source-bound candidate paths, the context that was examined, skipped-code assumptions, solver outcome and why an escalation was selected. Provide a context diagram, a measured bound-versus-finding chart and a useful review-note/export workflow. Present SAT as a report requiring review; UNSAT is local to the checked path and assumptions. Failed or unvisited sites remain visibly inconclusive. Preserve research limits beside the first finding rather than hiding them behind a long report.

## Gates still open

Original-tool cloud build and authored startup fixture; complete source/driver review; immutable workload/labels; driver parity and failure fixtures; final protocol and execution freeze; all scientific runs terminal; independent saved-output validation and fresh aggregation; first-output seals; UI/native/responsive/export/recovery checks; GitHub Pages CI, actual artifact and hosted-byte proof. No website or research result is complete yet. No outreach.

## Source-reading correction before freeze

The initial draft incorrectly paired changes in static block bound with changes in symbolic pathLength. A full-reference search found pathLength is consumed by Lib.symexPath → PathInfo.getPathInfo → getHeapBound, while Symex.symex translates every instruction in the supplied path. The corrected design varies only static bounds and fixes pathLength at5. Preserve this correction rather than claiming the original draft was already correct. No scientific outputs exist, so this is a design correction, not outcome-driven tuning.
