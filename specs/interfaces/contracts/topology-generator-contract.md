# TopologyGenerator Contract — implementation contract (Canonical Baseline)

## Purpose

The `TopologyGenerator` module generates deterministic ordered ternary topology from a depth request. It produces stable, ordered topology structures that preserve lineage relationships.

## Canonical responsibility

The `TopologyGenerator` module is the single authority for:

- generating the complete structural tree through the requested depth
- preserving stable ordering across topology elements
- preserving lineage relationships within generated topology

## Required inputs

- A `TopologyRequest` with a non-negative integer depth and an optional resource limit

## Required outputs

- All nodes in canonical order, the explicit leaf list, depth and counts, as defined in [branching semantics](../../algorithms/branching-semantics.pseudo.md)
- Topology diagnostics when generation fails or encounters invalid conditions

## Required behaviors

### Deterministic generation
- The same accepted depth request must always produce the same topology structure
- Topology generation must be reproducible across platforms, implementations, and execution contexts

### Stable ordering
- Topology elements must be ordered deterministically
- The ordering must not depend on platform-specific behavior, randomness, or execution order

### Stable lineage
- Lineage relationships between topology elements must be preserved and stable
- Lineage must not vary across invocations with the same input

### Diagnostics for invalid operations
- If topology generation encounters an invalid condition (e.g., invalid depth or projected count above the resource limit), produce a diagnostic
- Diagnostics must conform to `diagnostic-schema.md`

## Required diagnostics

- Diagnostics for rejected or invalid topology operations
- Rule IDs must conform to `rule-id-taxonomy.md`
- No silent omission of topology errors

## Invariants

1. Topology generation is deterministic
2. Ordering is stable and reproducible
3. Lineage is preserved across invocations
4. Invalid conditions produce diagnostics, not silent failures

## Prohibited shortcuts

- Must not produce non-deterministic topology
- Must not allow ordering to depend on platform-specific behavior
- Must not silently skip invalid conditions

## Relation to other contracts and specifications

- `branching-semantics.pseudo.md` — structural topology, independent of state assignment
- `topology-expansion.pseudo.md` — projection for generation planning
- `diagnostics-module-contract.md` — schema and taxonomy conformance requirements
