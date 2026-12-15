# ASH Pattern System

## 2.0.0-dev.1 · 2026-12-15

This development version aligns the fourth generator and all derived tables with ASH-Model 1.1.0. See [Migration](MIGRATION-GUIDE.md) before interpreting any saved identifier. This is an unreleased, incompatible change.

### Verify the development version

Run from this directory with Python 3.10 or later. Only the existing product automation and test suite use Python. No application runtime is included.

```sh
python3 tools/product/verify_canonical_data.py
python3 tools/product/verify_conformance_corpus.py
python3 tools/product/validate_schemas.py
python3 tools/product/validate_rule_registry.py
python3 tools/product/validate_traceability.py
python3 -m unittest discover -s tools/product/tests -v
```

The fixed tables and development metadata are supplied. For deliberate regeneration in a disposable copy, run `python3 tools/product/generate_conformance_corpus.py` and then `python3 tools/product/generate_canonical_data.py`. The corpus generator replaces its 2.0 output directory. The Git migration keeps the earlier versioned assets, historical validation reports and old release archive under `release/history/supplied-1.0/`. The standalone development bundle contains only the active files. See [test references](tools/product/tests/reference/README.md) for legacy test scope.

## Canonical Agnostic Repository

This repository is the platform-neutral, language-neutral specification baseline for the ASH Pattern System.

Its canonical math is self-contained in this repository: the full 9-bit state space `F2^9`, the fixed 16-member codeword set `C ⊂ F2^9`, XOR-by-codeword transitions, the averaging operator `T² = T`, and first-class branching semantics.

## Repository purpose

The ASH Pattern System is a platform-agnostic framework for:

- self-healing and self-correcting software
- deterministic diagnostics, recovery, fallback, containment, and safe halt
- platform-neutral transition, planning, and topology semantics
- downstream implementation conformance against a fixed canonical baseline

This repository defines:

- the canonical ASH state space as `F2^9` with 512 states
- the canonical codeword set `C ⊂ F2^9` as a fixed 16-member `[9, 4, 4]` doubly-even code with 32 orbits
- canonical XOR-by-codeword transitions, averaging, branching, topology expansion, and realm identity
- canonical admissibility, diagnostics, classification, recoverability, fallback, containment, and safe-failure semantics
- canonical contracts, diagnostic schema, taxonomy, and verification requirements
- versioned schemas, canonical data, examples, and conformance corpus artifacts for downstream validation
- governance, GitHub agents, wiki material, and handoff templates that reinforce the same canonical baseline

This repository does not define:

- a canonical programming language
- a canonical operating system or runtime
- a canonical build system or package manager
- a platform implementation or emitted artifact tree

## Repository map

- `VERSION` — current product version
- `product-manifest.json` — machine-readable product manifest
- `CHANGELOG.md` — release history for the canonical specification baseline
- `PRODUCT-STATUS.md` — current objective release-candidate status
- `PUBLIC-SPECIFICATION-API.md` — public APS compatibility surface
- `schemas/` — versioned JSON Schema entry points
- `canonical-data/` — versioned codewords, realms, orbits, transitions, policies, rule registry, and artifact index
- `conformance/` — versioned implementation-neutral conformance corpus
- `examples/` — valid and invalid schema examples
- `docs/00-repository-purpose.md` — repository role and boundaries
- `docs/01-design-philosophy.md` — governing design principles
- `docs/02-target-repository-shape.md` — canonical repository structure
- `docs/03-design-roadmap.md` — current canonical alignment roadmap
- `specs/core/` — state, codeword, diagnostic, classification, recovery, and identity specifications
- `specs/algorithms/` — transformation, averaging, branching, recovery, containment, topology, and planning semantics
- `specs/registries/` — canonical fallback policy registry
- `specs/interfaces/` — contracts, diagnostic schema, and rule-ID taxonomy
- `specs/verification/` — invariants, conformance categories, and acceptance requirements
- `handoff-templates/` — downstream delivery templates and conformance evidence requirements
- `tools/product/` — standard-library product generation, validation, conformance, and archive tooling
- `wiki/` — GitHub Wiki source pages aligned to canonical repository content
- `governance/` — repository rules, protected handoff/governance policy, and math-change notes
- `.github/scripts/` — original repository checks
- `.github/scripts/` — repository agent scripts
- `completion-evidence/` — traceability matrix for this local revision

## Intended use

An implementation agent should use this repository as the semantic authority for ASH Pattern System behavior.

Current local specification version is **2.0.0-dev.1**. Read the [explicit normative reconciliation](PUBLIC-SPECIFICATION-API.md#100-rc3-normative-reconciliation) before applying older module, invariant, topology-expansion, or registry prose. It identifies exactly which conflicting clauses are superseded by the existing context-bound and structural model; unaffected requirements remain binding. Diagnostic schemas reject blank explanation fields while semantic validation checks identity, chain integrity, and meaning.

If an implementation disagrees with this repository, the specification here wins. If repository wording drifts internally, the repository must be corrected to match its canonical baseline.

The repository remains in maintenance mode as a canonical baseline: future edits should preserve internal mathematical consistency and improve clarity, enforcement, and downstream conformance.

## Contributing

This project is licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

You must give credit to James Daley, Raven Forge Software, for the ASH Pattern System.

Outside contributions to this repository are not accepted. Pull requests and collaboration requests will not be reviewed or merged. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Copyright (c) 2026 James Daley, Raven Forge Software

The ASH Pattern System is licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

You may use, modify, and distribute this project, including for commercial purposes. The copyright stays with James Daley, Raven Forge Software.

You must give credit to James Daley, Raven Forge Software, for the ASH Pattern System. Keep that credit with every copy or product that uses this work. Keep the LICENSE and NOTICE files, keep the copyright lines in the source, and state the changes you make.
