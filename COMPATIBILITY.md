# Compatibility Policy

APS follows Semantic Versioning. Changes to public identifiers, required fields, canonical JSON, or conformance interpretation require a major version unless explicitly backward compatible.

## 2.0.0-dev.1 · 2026-12-15

This development version aligns the fourth generator and all derived tables with ASH-Model 1.1.0. See [Migration](MIGRATION-GUIDE.md) before interpreting any saved identifier. This is an unreleased, incompatible change.

The 2.0 wire masks and derived data are incompatible with the 1.0 snapshots. Bind to the entire development version and file hashes.

## Prior versions

Version 1.0.0-rc.3 closes a machine-schema gap for already-invalid blank explanations and records precise precedence for internal reference drift. It preserves rc.2 semantic record identities, operational predicates, topology output, fallback definition data, and all locked mathematics. Product-version metadata and whole-artifact hashes change; consumers must rebind them together. This is a corrective prerelease, not a new operational model.

During the 1.0 release-candidate series, a corrective prerelease may reconcile contradictory pre-stable artifacts before the first stable release. Version 1.0.0-rc.2 is such a correction: diagnostic IDs change because the identity now includes mandatory explanatory notes and details, machine schemas enforce already-required fields, and completed containment breaches return the already-required terminal SAFE_HALT. These are migration-requiring corpus/serialization corrections, not a claim of byte compatibility with rc.1. The mathematical and operational-context baselines do not change. A downstream binding must name the exact source commit as well as the product version; namespace `1.0` alone does not distinguish prerelease artifacts.
