"""Static feasibility of a prospective cyclic versus acyclic seed comparison."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sys
from time import monotonic

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.design_r06i import canonical, require
from scripts.plan_r05d import rules


def connected(nodes, edges):
    seen = {0}
    while True:
        expanded = seen | {b for a, b in edges if a in seen} | {a for a, b in edges if b in seen}
        if expanded == seen:
            return len(seen) == nodes
        seen = expanded


def cycle_and_signature(nodes, edges):
    incoming = Counter(b for _, b in edges)
    outgoing = Counter(a for a, _ in edges)
    signature = tuple((incoming[v], outgoing[v]) for v in range(nodes))
    # Remove zero-indegree vertices. A nonempty remainder contains a cycle.
    remaining = set(range(nodes))
    while remaining:
        sources = remaining - {b for a, b in edges if a in remaining}
        if not sources:
            break
        remaining -= sources
    # Independently check for a nonempty directed walk back to its source.
    reach = set(edges)
    for mid in range(nodes):
        reach |= {(a, b) for a, b in product(range(nodes), repeat=2)
                  if (a, mid) in reach and (mid, b) in reach}
    require(bool(remaining) == any((v, v) in reach for v in range(nodes)), 'cycle oracles disagree')
    match_pairs = [(i, j) for i, first in enumerate(edges)
                   for j, second in enumerate(edges) if i != j and first[1] == second[0]]
    match_count = sum(a * b for a, b in signature)
    require(len(match_pairs) == match_count, 'degree and occurrence-pair match counts disagree')
    participation = Counter(i for pair in match_pairs for i in pair)
    exposure = tuple(sorted(participation[i] for i in range(len(edges))))
    require(exposure == tuple(sorted(incoming[a] + outgoing[b] for a, b in edges)),
            'edge participation oracles disagree')
    return bool(remaining), signature, match_count, exposure


def census(nodes, edge_count):
    arcs = tuple((a, b) for a, b in product(range(nodes), repeat=2) if a != b)
    bins = defaultdict(lambda: ([], []))
    scanned, admissible = 0, 0
    for edges in combinations(arcs, edge_count):
        scanned += 1
        if any((b, a) in edges for a, b in edges) or not connected(nodes, edges):
            continue
        admissible += 1
        cyclic, signature, matches, exposure = cycle_and_signature(nodes, edges)
        if matches:
            bins[signature][int(cyclic)].append((edges, exposure))
    return bins, dict(
        nodes=nodes, edges=edge_count, simple_loopless_graphs=scanned,
        connected_nonreciprocal_graphs=admissible,
        matched_degree_signatures=sum(bool(dag and cycle) for dag, cycle in bins.values()),
        degree_matched_pairs=sum(len(dag) * len(cycle) for dag, cycle in bins.values()),
        participation_matched_pairs=sum(
            sum(a_exposure == b_exposure for _, a_exposure in dag for _, b_exposure in cycle)
            for dag, cycle in bins.values()
        ),
    )


def canonical_pair(cyclic, dag, label_maps):
    return min((tuple(sorted((labels[a], labels[b]) for a, b in cyclic)),
                tuple(sorted((labels[a], labels[b]) for a, b in dag))) for labels in label_maps)


def upper_sizes(seed_nodes, seed_edges, rhs, horizon):
    branches = horizon if len(rhs) >= 2 else min(horizon, (seed_edges - 2) // (2 - len(rhs)) + 1)
    return (seed_nodes + branches * any(3 in arc for arc in rhs),
            max(seed_edges, seed_edges + (len(rhs) - 2) * branches))


def review(protocol, deadline):
    table = []
    chosen = None
    for nodes, edges in protocol['graph_census']:
        require(monotonic() < deadline, 'static review time cap')
        bins, row = census(nodes, edges)
        table.append(row)
        if chosen is None and row['degree_matched_pairs']:
            chosen = nodes, edges, bins
    require(monotonic() < deadline, 'static review time cap')
    grammar = list(rules())
    require(len(grammar) == protocol['rule_count'], 'grammar count')
    report = dict(census=table, pairs=[], decision='close_no_degree_matched_pair',
                  scientific_status='untested', world_transitions=0,
                  empirical_assay_rows_scored=0)
    if chosen is None:
        return report

    nodes, edges, bins = chosen
    label_maps = tuple(permutations(range(nodes)))
    pairs = sorted({
        canonical_pair(cyclic, dag, label_maps)
        for dags, cycles in bins.values() for dag, _ in dags for cyclic, _ in cycles
    })
    for cyclic, dag in pairs:
        cy, cy_degree, cy_matches, cy_exposure = cycle_and_signature(nodes, cyclic)
        ac, ac_degree, ac_matches, ac_exposure = cycle_and_signature(nodes, dag)
        require(cy and not ac and (cy_degree, cy_matches) == (ac_degree, ac_matches),
                'canonical pair changed admission')
        report['pairs'].append(dict(cyclic=cyclic, acyclic=dag, degree_signature=cy_degree,
                                    initial_matches=cy_matches, cyclic_exposure=cy_exposure,
                                    acyclic_exposure=ac_exposure))
    plan = protocol['prospective_panel']
    horizon = plan['horizon']
    slots = len(pairs) * len(grammar) * 2 * (len(plan['uniform_states']) + len(plan['lex_schedulers']))
    peak_nodes, peak_edges = (max(values) for values in zip(*(
        upper_sizes(nodes, edges, rhs, horizon) for rhs in grammar
    )))
    peak_matches = peak_edges * (peak_edges - 1)
    admitted = (slots <= plan['max_slots'] and slots * horizon <= plan['max_successful_events']
                and peak_nodes <= plan['node_cap'] and peak_edges <= plan['edge_cap']
                and peak_matches <= plan['match_cap'])
    report.update(
        minimum_seed_size=[nodes, edges], pair_count=len(pairs), branches=slots,
        successful_event_upper_bound=slots * horizon,
        size_upper_bounds=dict(nodes=peak_nodes, edges=peak_edges, matches=peak_matches),
        decision='static_gate_passed' if admitted else 'close_static_budget_or_domain_gate_failed',
    )
    require(monotonic() < deadline, 'static review time cap')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--output', type=Path)
    group.add_argument('--verify', type=Path)
    args = parser.parse_args()
    protocol_bytes = (ROOT / 'protocols/r06k.json').read_bytes()
    protocol = json.loads(protocol_bytes)
    for name, digest in protocol['pins_sha256'].items():
        require(sha256((ROOT / name).read_bytes()).hexdigest() == digest, f'pin {name}')
    binding = dict(protocol_id=protocol['protocol_id'], protocol_sha256=sha256(protocol_bytes).hexdigest())
    if args.output:
        args.output.mkdir(parents=True)
        (args.output / 'started.json').write_bytes(canonical(binding))
    try:
        receipt = canonical(review(protocol, monotonic() + protocol['static_wall_seconds']) | binding)
        if args.verify:
            require(args.verify.read_bytes() == receipt, 'design receipt mismatch')
        else:
            (args.output / 'receipt.json').write_bytes(receipt)
        print(receipt.decode(), end='')
    except Exception as exc:
        if args.output:
            (args.output / 'failure.json').write_bytes(canonical(binding | dict(error=str(exc))))
        raise


if __name__ == '__main__':
    main()
