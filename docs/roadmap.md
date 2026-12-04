# Revised implementation boundaries

1. **R00 — Audit.** Mathematical proofs, corrected semantics, fixed small fixtures,
   compact reproducible receipt. Stop after reviewable audit evidence.
2. **R01 — Reference kernels.** C++20 graph execution and SKI evaluation; independent
   Python graph replay and independent lambda semantics; transactional caps,
   stable identity, checkpoint/RNG contracts, overflow and corruption tests.
3. **R02 — Calibration.** Validate motif and causal measurements against known
   controls. Freeze numerical outcomes, effect thresholds, nulls, partitions,
   multiplicity policy, budget, and candidate promotion requirements.
4. **R03 — Baseline census.** Only after its own registered protocol. Preserve all
   attempts, errors, censored runs, and not-started cells. Do not rerun selectively.
5. **R04 — Conditional validation.** Held-out interventions and prediction only
   for candidates that pass frozen gates. Zero candidates is a valid completion.
6. **R05 — Extension proposal.** A two-edge LHS is a new experiment, never an
   implicit modification of the baseline grammar.

## Current position

R00–R02 engineering/calibration stages are complete. R03b completed its registered
two-event discovery subset; it did not execute a full-panel census or promote
candidates. [R04a](../reports/r04a.md) closed conditional validation without launch,
with no candidate statistics evaluated and no intervention effects measured.
All 16,774 reserved jobs remain unopened. [R05a](../reports/r05a.md) completed the
two-edge extension proposal and static design audit, including matching/aliasing
semantics, an explicit nonconfluent rule, and required controls.
[R05b](../reports/r05b.md) implemented the separate C++20 G2 reference kernel and
validated the full registered matrix against independent Python replay in release
and sanitizer builds. [R05c](../reports/r05c.md) calibrated exact match-weighted
exposure, bounded survival with terminal probability mass, and synthetic paired
bookkeeping against independent controls. [R05d](../reports/r05d.md) audited static
feasibility over all 969 rules and 14 seeds. The current measurements do not support
the full conditional 50-event panel; kernel size compatibility did not satisfy
that gate. [R05e](../reports/r05e.md) audited a long-horizon observer design and
registered synthetic calibration matrix. It also established a geometric ceiling
below the frozen structural-effect threshold for all fresh-node conditional
event-50 cells under the proposed density-minus-null-mean contrast. A preserved
software failure was repaired in a new static attempt without changing inputs.
[R05f](../reports/r05f.md) implemented the versioned supplied-state observer and
passed its source-bound synthetic calibration: 56 queries, 917,504 independently
replayed draws and coverage of all 32 known small-graph means. Constant samples
remain unresolved. This completes the metrology milestone; it does not remove
the geometric ceiling or authorize a scientific campaign.
[R05g](../reports/r05g.md) completed the read-only readiness and hypothesis review
over all 13,566 cells, preserving the prior counts and exclusions. It confirmed
conditional observer size support while retaining the failed readiness gate and
unregistered scientific requirements. The maximum fresh-node event-50 density
ceiling is 9/425, below 0.05 for the proposed density-minus-null contrast; this
does not bound every possible G2 hypothesis or the paired intervention effect.
[R06a](../reports/r06a.md) completed the separately registered analytical
observable/hypothesis review, with fixed synthetic scaling and null controls.
Among four candidates, 2R/E met the declared edge-allocation criteria and is
recommended only for a separate implementation/calibration stage. Undefined
null mass in the support and occurrence fractions was retained. No production
metric, scientific threshold or scientific eligibility was changed.
[R06b](../reports/r06b.md) implemented a separate edge-budget reference observer
and passed its source-bound synthetic calibration over 892 quota slots and
1,114,112 independently replayed draws. All 48 known-mean intervals covered truth;
undefined slots and unresolved constants remained explicit. Synthetic paired
bookkeeping preserves missing parents, eligibility changes and inherited splits.
[R06c](../reports/r06c.md) completed static scientific design/feasibility: strict
deletion has no distinct matched sham, while four-edge rewiring passed 880 fixed
static controls. Nine power and 27 work scenarios quantify conservative requirements
without adopting scientific thresholds, parents or campaign budgets. [R06d](../reports/r06d.md) implements a separate native atomic rewiring kernel.
All 5,292 cases matched independent replay in release and ASan/UBSan, including
allocator continuation, intervention provenance, inherited partitions and terminal
controls. [R06e](../reports/r06e.md) checked admission for the full original population
before cost calibration: all 40,698 parent/scheduler rows lack an eligible induced
dyad patch at time zero. Detector calibration passed 5,065 independent controls;
all 162,792 branch slots remain unstarted. Full-horizon completion and budgets
remain unmeasured. [R06f](../reports/r06f.md) reviewed supplied-state and endogenous parent designs
over 30,039 static rows. All three supplied pairings are eligible, but 612 prospective
orientation slots cannot complete 50 events; generated-parent scenarios also lack
full conditional observer-domain guarantees. [R06g](../reports/r06g.md) completed the full supplied-state engineering panel
with a canonical patch adapter: all 34,884 native histories matched independent
Python replay. There were 27,670 horizon completions and 7,214 early stops, with
36 empty endpoints and no censored/unstarted slots. Full-panel completion remains
failed. [R06h](../reports/r06h.md) verified all saved batches and identified
match exhaustion in all 7,214 early stops, including 6,602 under rules with
nondecreasing edge count. Completion differed between target and sham in 143
parent/scheduler rows. Python replay and retained native histories dominated the
measured time and storage. [R06i](../reports/r06i.md) specified a proposed outcome
based on the fraction of the 50-event horizon completed, with companion reach
and joint structural outcomes. Its bounds passed 10,000 synthetic checks.
[R06j](../reports/r06j.md) implemented a synthetic adapter that validates the
roster and orientation records, preserves known reach with missing structure,
and computes exact weighted bounds by scheduler.
[R06k](../reports/r06k.md) reviewed a prospective cyclic–acyclic comparison and
specified persistence across ten subsequent rewrites. It found 12 degree-matched
pair classes at five vertices and five edges. The full design exceeded its
registered workload ceilings and closed at the static gate. A revised comparison
requires a new population or budget registration.
No shorter atlas or selected subgrammar is authorized as a repair. This is a design transition,
not a finding that the one-edge rules failed a scientific effect test.

Discovery, detector development, validation, and final testing use disjoint parent
trajectory groups. All branches/interventions inherit their parent's partition.
Compare baseline features B against B plus motifs on the same frozen prediction
target. Lack of significance alone is not a rejection of an effect hypothesis.

Size caps must permit the registered event horizon. Budget calibration precedes
production registration. Protocol changes produce a new version and retain
previous evidence. Public commits contain source, protocols, small fixtures and
reports; exclude private settings, local binaries, and bulk generated runs.
