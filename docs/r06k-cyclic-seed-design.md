# R06k cyclic seed comparison and persistence design

The prospective question is whether cyclic seeds increase the frequency of
new, persistent reciprocal structure under the same G2 rewrite rules as
matched acyclic seeds. The earlier panel supplied the reciprocal structure
before rewriting. This design starts both arms with zero reciprocal pairs.
R06k registers the finite static design and checks its seed and budget gates.
[Original engineering admission](../reports/r06e.md) · [Supplied-state panel](../reports/r06g.md)

## Seed population and matching

Census all weakly connected, loopless directed simple graphs with 3 through 5
vertices and 3 through 5 edges. Exclude reciprocal pairs in both arms. Match
cyclic graphs to DAGs at the same vertex and edge counts with the same
in-degree and out-degree at each labeled vertex. Require a positive number
of eligible G2 matches. Use the smallest (vertex count, edge count) with at
least one match. Keep every matched pair at that size up to simultaneous
vertex relabeling. The lexicographically smallest ordered pair of edge lists
represents each class. The static receipt retains denominators at every size.

Exact labeled degree matching gives the same G2 match count. Every eligible
two-edge path binds three distinct vertices because the seed graphs have
neither loops nor reciprocal arcs. Check the cycle classification using
source removal and transitive reachability, and compare degree formulas with
enumerated ordered edge pairs. The distribution of eligible paths touching
each edge can differ even when their total number agrees. Report exact
participation matches for every size and each retained pair's participation
profile. This is a contrast between specific wirings with matched degrees
and initial path counts. Cycle status and other consequences of rewiring,
including changes in individual edge participation, travel together.

Match each retained seed pair under every canonical G2 rule and the same
scheduler. With the same initial sizes and law, vertex and edge counts agree
at every event index reached in both arms. Different terminal times are
part of the outcome. The comparison does not select branches by later size
or completion. Both seeds use sorted endpoint lists to assign occurrence IDs.
Use uniform match scheduling with the four fixed initial integer states in
the protocol, paired across both arms. Use lex-first and lex-last as separate
sensitivity strata with one trajectory per arm. Fixed states and deterministic
schedulers define this finite population of runs.

## Primary outcome and interpretation

A qualifying structure is an induced patch on four distinct vertices
containing exactly two disjoint reciprocal dyads. At first qualification,
all four edge occurrences must have been emitted after initialization. Use
the same four occurrence IDs and vertices to check the next ten successful
events. At each recorded state the same four occurrences must remain live
and the induced patch must still have exactly those edges. A replacement
with identical endpoints starts a new candidate. Inspect all candidates
first qualifying by event 40, so successful follow-up fits within the
50-event horizon. The branch outcome is one when any qualifying structure
satisfies the criterion, and zero after 50 verified events or verified
terminality if no candidate has passed. If execution is interrupted before
resolution, use [0, 1]. A witnessed success remains one after interruption.
Retain the exact event count and distinguish verified terminality from a
resource stop. Record the fraction of events completed and horizon reach
as companion outcomes.

This measures appearance and persistence in the event record. The future
trajectory checker needs occurrence provenance, induced edge sets and
verified prefix coverage. Behavioral influence would require a separate
controlled intervention on a verified persistent patch, such as the
degree-preserving target and sham rewirings in R06d, with their eligibility
checked on that snapshot. [Rewiring design](r06d-assay.md)

## Finite population decision

For the uniform scheduler, average paired cyclic-minus-acyclic outcomes
over four fixed states, giving every rule and every minimum-size pair equal
weight. Use all registered slots. Form a contrast interval by subtracting
the upper acyclic mean from the lower cyclic mean, and vice versa. Report
each deterministic scheduler separately and keep those observations out of
the primary contrast. This is finite-population accounting with outcome
bounds. The streams and graph pairs provide no basis for a sampling
confidence interval about unseen laws, seed sizes or scheduler states.

Use an absolute five-percentage-point increase as the prespecified
meaningful finite-panel contrast. A lower bound of at least 0.05 clears this
criterion. An upper bound below 0.05 counts against that average-sized
advantage. Otherwise the result is inconclusive. A finite-panel average
cannot decide an existential claim about individual rules.

Close the design if there is no matched pair or if the complete
minimum-size panel exceeds the frozen branch, event or observer domain
bounds. The limits of 40,000 branches and 2,000,000 successful events are
planning ceilings of the same order as the verified engineering run.
Conditional size bounds follow from the G2 count laws. Empirical runtime,
storage and detector cost still require measurement. A later execution
registration must reserve a wall and byte budget and retain interrupted
or unstarted slots if it runs out. A failed gate does not trigger selection
of a favorable rule, a shorter persistence window or a replacement cohort.
