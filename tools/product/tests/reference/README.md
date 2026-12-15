# Regression references

The three files below were copied without content changes from the supplied ASH-Model 1.1.0 data directory. They are covered by the included MIT license. James Daley, Raven Forge Software, 2026.

| Local file | Original file | Coverage |
|---|---|---|
| ash-model-codewords.csv | data/codewords.csv | All masks in sorted wire order |
| ash-state-reference.csv | data/ash-state-reference.csv | 512 realms and their orbit representatives |
| branch-topology.json | data/branch-topology.json | 121 nodes, including 81 leaves, for the zero root |

The source snapshots have no Git history. The 1.0 tests that compare a checkout with historical release commits would also require the previous coordinate embedding and prior release payload. Those contracts apply only to the old release. The 2.0 development tests use two local SHA-256 commitments in their place.

- `locked-files.sha256.json` pins the bytes of the fifteen listed 2.0 mathematical, context, policy and specification artifacts for regression detection. The hashes capture this revision and do not independently establish correctness. Cross-checks against ASH-Model and exhaustive integer XOR tests supply separate evidence.
- `semantic-records.sha256.json` contains one digest per complete expected vector from four supplied 1.0.0-rc.3 streams, migrated separately from the 2.0 generator. Start with each original JSON row, replace the old CW-01 signature in fields and text with 000011101, set product version to 2.0.0-dev.1 and schema version to 2.0. For each expected diagnostic, recompute its identifier from the nine semantic fields in the diagnostic specification, then remap all parent and root references. Hash the entire row after lexicographic key sorting and compact JSON serialization with ASCII escaping and no trailing newline. No other changes are allowed. The test compares every migrated row, in order.

The original APS ZIP remains the source for the 1.0 historical tests and release files. No comparison against remote Git commits is claimed. This development tree has its own regression baseline. Use the original package separately for historical checks.

To reproduce the before/after comparison from the supplied APS archive, run `python3 tools/product/tests/compare_aps_snapshot.py PATH_TO_ORIGINAL_ZIP` from the corrected APS root. The script reads the ZIP directly and compares orbit **ID strings**, which are ranks of sorted representatives. The numeric representative can differ from that rank.
