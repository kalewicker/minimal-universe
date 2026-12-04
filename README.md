# Minimal Universe

Bounded experiments in recursive rewriting, with explicit mathematical limits,
reproducible checks, and a separation between structure and causal organization.

The current milestone is **R06j**. The two-edge graph kernel and independent
Python replay agreed on all 34,884 engineered intervention branches. Of these,
7,214 exhausted their eligible matches before event 50. The terminal-outcome
adapter now accounts for early stops and interrupted observations. Endogenous
formation of persistent structures and their held-out predictive value remain
open scientific questions. [Panel results](reports/r06g.md) ·
[Terminal outcomes](reports/r06j.md)

The next scientific design decision is the claim the parent population can
support. Engineered reciprocal pairs support a question about how rewiring
affects subsequent activity. Testing whether cyclic seeds generate persistent
organization requires a prospective same-rule cyclic/acyclic comparison,
growth controls and a structural persistence measure. The original 14
engineering seeds supplied zero eligible intervention patches at time zero.
[R06e admission review](reports/r06e.md) · [Roadmap](docs/roadmap.md)

## Run the audit

Requires Python 3.10+; no third-party dependencies.

```sh
python3 -B -m unittest discover -s tests -v
python3 -B scripts/audit_r00.py --output /tmp/minimal-universe-r00.json
python3 -B scripts/audit_r00.py --verify reports/r00.json
```

The checker refuses to overwrite an output. The checked-in compact receipt binds
the protocol and checker by SHA-256. It contains no machine-local paths or settings.

## Scope and next steps

- [Formal audit](docs/r00-audit.md): proofs and their limits.
- [Corrected semantics](docs/semantics.md): graph baseline and iota evaluator contract.
- [Milestones](docs/roadmap.md): staged implementation boundaries.
- [R00 protocol](protocols/r00.json): fixed fixture matrix and acceptance criteria.

## Build and use the C++20 kernels

```sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build -j 4
ctest --test-dir build --output-on-failure
./build/msru graph examples/feedback.txt
./build/msru iota '(i i)' 10000 100000 x
./build/msru graph examples/feedback.txt 5 /tmp/mu-checkpoint.txt
./build/msru resume /tmp/mu-checkpoint.txt
```

The iota identity example returns normal form `x`. Checkpoint output refuses to
overwrite an existing file. [Kernel contracts](docs/r01-kernels.md) explain the
formats, RNG, resource bounds, and remaining limitations.

Run the independent graph and lambda comparison matrix (several minutes):

```sh
python3 -B scripts/verify_r01.py --binary build/msru \
  --output results/r01-recheck.json --trace results/r01-recheck.jsonl \
  --compare reports/r01-release-parallel.json
```

Use new output names for each run. [R01 results](reports/r01.md) distinguish the
verified kernel behavior from the unimplemented measurement and discovery stages.
The Python checkers remain specification oracles, not production simulators.

## Measurement calibration

```sh
python3 -B scripts/calibrate_r02.py --output /tmp/minimal-universe-r02.json
```

The [R02 contract](docs/r02-measurements.md) defines induced multigraph motifs,
exact degree-conditioned nulls, exposure-adjusted persistence, synthetic paired
effects, and promotion gates. [Results and limits](reports/r02.md) include all
registered calibration counts. Calibration did not run discovery or a real causal
assay; the subsequent descriptive discovery milestone is recorded below.

## Descriptive discovery atlas

[R03a design and feasibility](docs/r03-design.md) freezes a complete planned panel
of 27,720 jobs at a two-event budget, with discovery and holdout partitions fixed
in advance. The [static audit](reports/r03a.md) verified every job without running
world dynamics. The [observer/runner pilot](reports/r03p.md) has passed on its fixed
engineering panel; its [execution contract](docs/r03-runner.md) describes timeouts,
storage accounting, and holdout protection.

The [R03b execution contract](docs/r03-atlas.md) and source seal governed one
completed discovery attempt: 10,946 jobs, 21,876 native events, and 32,822 observed
snapshots independently verified. All 16,774 holdout jobs remain reserved.
[R03b results](reports/r03b.md) preserve early terminations, undefined measurements,
degenerate nulls, and motif exclusions. No candidates were promoted. The 50-event
intervention gate is unchanged.

The [R04a eligibility closeout](reports/r04a.md) verified the public receipts and
closed conditional validation without launching it: this descriptive registration
supplies no eligible candidates, and intervention effects remain unmeasured.
Verify it from a public clone with
`python3 -B scripts/audit_r04.py --verify reports/r04a.json`.
The [R05a two-edge proposal](docs/r05-two-edge.md) now defines directed path
replacement, ordered occurrence matching, aliases, atomic events, ancestry,
scheduling, and required controls. Its [static audit](reports/r05a.md) passed on
790 multigraph fixtures and the 969-rule census; an overlapping-match example
demonstrates a nonconfluent rule. Verify it with
`python3 -B scripts/audit_r05.py --verify reports/r05a.json`.
The [R05b G2 reference kernel](docs/r05b-kernel.md) is now implemented in a separate
C++20 project. [Release and sanitizer validation](reports/r05b.md) matched the
independent Python oracle on 15,433 cases, 73,709 primary events and all checkpoint
restorations per build.

```sh
cmake -S g2 -B build-g2 -DCMAKE_BUILD_TYPE=Release
cmake --build build-g2 -j 4
ctest --test-dir build-g2 --output-on-failure
./build-g2/mu-g2 run examples/g2-path.txt
```

The [R05c exact measurement calibration](reports/r05c.md) now verifies match-weighted
exposure, untouched-occurrence survival, terminal probability mass and synthetic
target/sham bookkeeping. It passed 10,239 exposure and 41,832 survival cases against
independent exact controls. Verify it without native binaries or bulk data:

```sh
python3 -B scripts/calibrate_r05c.py --verify reports/r05c.json
```

The [R05d static feasibility review](reports/r05d.md) checked all 969 rules and 14
seeds across horizons zero through 50. Kernel size limits fit the conditional
50-event projections, but current measurement domains do not support the full
panel. No campaign was launched and the 50-event requirement remains unchanged.

```sh
python3 -B scripts/verify_r05d.py --verify reports/r05d.json
```

The [R05e observer design](reports/r05e.md) now specifies larger-state exposure,
sampled degree-conditioned nulls with Monte Carlo uncertainty, and observed
identity tracking. Its static audit also shows that the proposed density-minus-null
contrast cannot reach the frozen 0.05 threshold in any of the 7,420 fresh-node
cells with count-permitted event-50 projections. No threshold or hypothesis was
changed, and no null sampling or campaign was run.

```sh
python3 -B scripts/audit_r05e.py --verify reports/r05e.json
```

The [R05f observer](docs/r05f-observer.md) is implemented and its
[source-bound synthetic calibration](reports/r05f.md) passed all 56 queries and
917,504 independently replayed null draws. All 32 small known-mean intervals
covered their exact means. Larger controls passed invariants; their unknown null
means have no coverage claim. Constant samples remain unresolved.

```sh
python3 -B scripts/calibrate_r05f.py --verify reports/r05f.json
```

The [R05g readiness review](reports/r05g.md) now consolidates the full 13,566-cell
panel. The calibrated observer fits all 9,520 conditional size projections, but
reachability and scientific eligibility remain unestablished. All 7,420 fresh-node
projections have reciprocal-density ceilings at most 9/425 (about 0.02118), below
the frozen 0.05 threshold for the proposed density-minus-null contrast. All
unavailable/undefined cells and motif exclusions remain visible.

```sh
python3 -B scripts/review_r05g.py --verify reports/r05g.json
```

The [R06a observable design review](reports/r06a.md) compared four fixed candidates
on 819 synthetic graph fixtures and 135,086 exact labelled null permutations.
It recommends **2R/E**, reciprocal pairs per edge-occurrence budget, for a
separate versioned implementation and calibration. This proposed edge-allocation
question avoids isolate dilution while explicitly charging loops and redundant
parallel copies to the budget. Other candidates' undefined null outcomes remain
visible; no null mean was computed by discarding them.

```sh
python3 -B scripts/design_r06a.py --verify reports/r06a.json
```

The [R06b reference observer](docs/r06b-observer.md) now implements the separate
edge-budget metric and [passed synthetic calibration](reports/r06b.md). All 892
query slots were retained, including undefined requests; all 48 known-mean
intervals covered their truth. Every one of 1,114,112 sampled draws matched an
independent permutation replay and score. Constant samples remain unresolved.

```sh
python3 -B scripts/calibrate_r06b.py --verify reports/r06b.json
```

G2 scientific status remains untested and campaign readiness remains blocked.
[R06c scientific design review](reports/r06c.md) completed the fixed intervention
census and conservative power/work scenarios. Strict deletion has no distinct
matched sham; four-edge rewiring passed 880 static control checks. Parent sampling,
scientific thresholds and production budgets remain unregistered. [R06d](reports/r06d.md) now implements a separate atomic rewiring kernel and
passes independent replay of 5,292 synthetic cases in both release and sanitizer
builds. R02 criteria remain unchanged. [R06e admission review](reports/r06e.md) found no eligible time-zero patch in
any of the 40,698 original rule/seed/scheduler rows. All 162,792 prospective branch
slots remain unstarted; full-horizon costs and completion are unmeasured. [R06f parent-population review](reports/r06f.md) compared engineered pairings
with fixed endogenous-generation windows. [R06g](reports/r06g.md) completed that distinct supplied-state engineering
calibration: all 34,884 branches matched independent replay; 27,670 reached 50
events and 7,214 stopped early. All 36 empty endpoints remain explicit. Full-panel
completion failed. [R06h](reports/r06h.md) verified the saved panel and found
6,602 early stops under rules that preserve or grow the edge count. Python replay
accounted for 78.0% of the run time and native histories for 94.2% of retained bytes.
[R06i](reports/r06i.md) checked a proposed terminal-aware outcome on 10,000
synthetic orientation quartets. It measures the fraction of 50 events completed
and bounds unresolved outcomes using verified prefixes. [R06j](reports/r06j.md)
implemented the synthetic adapter for roster validation and exact scheduler-level
bounds. Scientific sampling and adoption remain unresolved.

```sh
python3 -B scripts/design_r06c.py --verify reports/r06c.json
```

Public repository: https://github.com/kalewicker/minimal-universe

The R06d synthetic engineering matrix can be reproduced independently:

```sh
cmake -S g2_assay -B build-r06d -DCMAKE_BUILD_TYPE=Release
cmake --build build-r06d -j 4
python3 -B scripts/verify_r06d.py --binary build-r06d/mu-g2-assay --verify reports/r06d-release.json
```

Verify the static R06e admission receipt:

```sh
python3 -B scripts/audit_r06e.py --verify reports/r06e.json
```

Verify the static parent-population design review:

```sh
python3 -B scripts/design_r06f.py --verify reports/r06f.json
```

R06g uses a separate adapter over the frozen assay kernel:

```sh
cmake -S g2_calibration -B build-r06g -DCMAKE_BUILD_TYPE=Release
cmake --build build-r06g -j 4
```

The full local histories remain under ignored `results/`; public receipts retain
completion denominators and per-batch output hashes. See the
[R06g contract](docs/r06g-calibration.md) for attempt limits and verification scope.
