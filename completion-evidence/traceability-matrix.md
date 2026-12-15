# Traceability Matrix

Local APS 2.0.0-dev.1. Rows map checks to requirements. See the separate verification log for actual results.

| Requirement | Rule IDs | Normative source | Schema/data | Conformance vectors | Evidence | Status |
|---|---|---|---|---|---|---|
| Preserve full `F2^9` state space and 512 realms. | `ASH-STATE-001`, `ASH-REALM-001` | `specs/core/ash-state-space.pseudo.md` | `schemas/2.0/ash-state.schema.json`, `canonical-data/2.0/realms.json` | `conformance/2.0/vectors/states.jsonl`, `realm-identities.jsonl` | `python3 tools/product/verify_canonical_data.py` | MAPPED |
| Preserve exact 16-member codeword set and closure. | `ASH-CODEWORD-001` | `specs/core/codeword-set.pseudo.md` | `canonical-data/2.0/codewords.json` | `conformance/2.0/vectors/codewords.jsonl` | Product unit tests and canonical verifier | MAPPED |
| Assign every well-formed state one orbit. | `ASH-ORBIT-001` | `specs/core/state-admissibility.pseudo.md` | `canonical-data/2.0/orbits.json` | `states.jsonl`, `reachability.jsonl` | `test_orbits_partition_all_512_states` | MAPPED |
| Define pairwise reachability as codeword-difference membership. | `ASH-TRANSITION-001`, `ASH-ORBIT-001` | `specs/core/state-admissibility.pseudo.md` | `schemas/2.0/reachability-result.schema.json` | `conformance/2.0/vectors/reachability.jsonl`, `transformations.jsonl` | Conformance verifier | MAPPED |
| Preserve `b7` across canonical transitions. | `ASH-TRANSITION-001` | `specs/core/codeword-set.pseudo.md` | `canonical-data/2.0/mathematical-properties.json` | `transformations.jsonl` | `test_codewords_are_closed_rank_four_and_preserve_b7` | MAPPED |
| Separate malformed input from operational health. | `ASH-INPUT-001`, `ASH-CLASSIFICATION-001` | `specs/core/state-admissibility.pseudo.md`, `state-validity-diagnostics.pseudo.md` | `schemas/2.0/state-input.schema.json`, `state-assessment.schema.json` | `state-assessments.jsonl`, `diagnostics.jsonl` | Schema and conformance validators | MAPPED |
| Define correction, fallback, containment, failure, and halt without overlap. | `ASH-RECOVERY-001`, `ASH-FALLBACK-001`, `ASH-CONTAINMENT-001`, `ASH-HALT-001` | `specs/core/recoverability-semantics.pseudo.md`, `specs/algorithms/recovery-fallback-semantics.pseudo.md` | `recovery-result.schema.json`, `fallback-policy-definition.schema.json`, `containment-record.schema.json`, `safe-halt-record.schema.json` | `recovery.jsonl`, `fallback.jsonl`, `containment.jsonl`, `safe-halt.jsonl` | Conformance verifier | MAPPED |
| Define deterministic topology IDs, ordering, lineage, and counts. | `ASH-TOPOLOGY-001` | `specs/algorithms/branching-semantics.pseudo.md` | `topology-request.schema.json`, `topology-node.schema.json`, `topology-result.schema.json` | `topology.jsonl` | `test_topology_depth_two_is_deterministic` | MAPPED |
| Define axiom, generation, emission, and diagnostic product surfaces. | `ASH-AXIOM-001`, `ASH-GENERATION-001`, `ASH-EMISSION-001`, `ASH-DIAGNOSTIC-001` | `specs/algorithms/axiom-evaluation.pseudo.md`, `generation-planning.pseudo.md`, `specs/interfaces/diagnostic-schema.md` | Required schemas under `schemas/2.0/` | `axioms.jsonl`, `generation-plans.jsonl`, `materialization-boundary.jsonl`, `diagnostics.jsonl` | Schema and conformance validators | MAPPED |
| Publish machine-readable product data. | `ASH-CONFORMANCE-001`, `ASH-RELEASE-001` | `PUBLIC-SPECIFICATION-API.md` package | `schemas/2.0/`, `canonical-data/2.0/`, `product-manifest.json` | All corpus vectors | Product validators | MAPPED |
| Development archive only | `ASH-RELEASE-001` | `RELEASE-PROCESS.md` | `product-manifest.json` | Packaging unit tests | Local development copy | UNRELEASED |
| Document reporting | `ASH-SECURITY-001` | `SECURITY.md` | `schemas/2.0/release-evidence.schema.json` | Release-readiness validation | No release certification | UNRELEASED |
| Retain governance tools | Protected-surface policy | `governance/` | GitHub scripts | Hosted governance validation | Local copy only | UNRELEASED |

## Notes

This matrix maps the development product surfaces. Final publication approval remains owner-controlled and is not represented as completed here.
