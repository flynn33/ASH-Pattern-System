# Migrating from APS 1.0.0-rc.3 to local 2.0.0-dev.1

The reference is ASH-Model 1.1.0, `src/ash_model/code.py` lines 29–48 and `data/codewords.csv`. In display order, APS calls the eighth coordinate `b7` and the ninth `b8`. Coordinate 1 is most significant. Code translations leave the eighth bit unchanged and can flip the ninth. Every mask has even total parity. All 512 vectors remain structural states. Restricting input to the 256 even-parity states belongs to the ASH-Model application branch profile.

## What breaks

- The sorted ranks 01, 02, 04, 07, 09, 10, 12 and 15 select different masks. For example, APS-CW-09 now means 100110001. The four-bit message for this mask is 0001, independent of the sorted rank.
- With raw nine-bit inputs held fixed, 4,096 of 8,192 transition targets and 256 of 512 orbit IDs change. Reachability and averaging must use the regenerated sets. Raw bit strings retain their realm IDs.
- Canonical data, conformance and schemas use 2.0 paths. The orbit field `b7` replaces `b8`. Realms and transformation vectors now expose both low-order bits. Each `b8` field describes an actual observed bit. A transition no longer has to preserve it. Diagnostic wrappers and records use schema 2.0. Codeword examples, diagnostic identities and affected chain references were rebuilt.
- Product metadata describes an uncommitted development copy. Only this development status permits an absent revision or tag. The codeword file SHA-256 is `71fe3475a9dd9814a4dfcd845c5135003dc404a9b6539abe86d309c12060c68e`.

## Registry transport and topology checks

This unreleased 2.0.0-dev.1 revision tightens validation of three transport wrappers. Their `schema_version` must be `2.0` and `product_version` must be `2.0.0-dev.1`. The complete payload and outer ID must match the same entry. The raw canonical tables and their SHA-256 values remain unchanged. A valid state does not automatically qualify as a codeword.

| Wrapper schema | Outer ID | Required data |
|---|---|---|
| [Codeword](schemas/2.0/codeword.schema.json) | The row's `codeword_id` | One complete row from `canonical-data/2.0/codewords.json` |
| [Transition entry](schemas/2.0/transition-entry.schema.json) | The row's `transition_id` | One complete row from `canonical-data/2.0/transitions.json` |
| [Codeword set](schemas/2.0/codeword-set.schema.json) | `APS-CODEWORD-SET-2.0` | The complete versioned `codewords.json` document in canonical rank order |

The local set ID names the entire versioned artifact. For a positive example, [CW-09](examples/valid/codeword.json) carries 100110001. The [retired mask](examples/invalid/codeword-legacy.json) has the right weight and still fails. Changing the ID on a valid transition or substituting one duplicate for a required word also fails. Consumers can validate with the corresponding Draft 2020-12 schema. The supplied product checker compares the deployed schemas with the generated registry and checks the examples.

The seven topology vectors cite [branching semantics](specs/algorithms/branching-semantics.pseudo.md) for the complete ordered tree. The planner takes the node list from that result. The transformation stream and scenario records now name specific source files. Their expected outputs are unchanged. The [averaging precondition](specs/algorithms/averaging-operator-semantics.pseudo.md) now requires the complete canonical subgroup with each word exactly once. A nonempty arbitrary subset is insufficient for the projection proof. Only that specification's digest changed in the 15-file regression lock.

## Choosing the correct migration

1. Keep the old data, source version, map from features to coordinates and original diagnostics. Write migrated records separately. If provenance or bit meanings are missing, re-encode the raw inputs before training or replay.
2. For old masks alone, exchange the final two bits exactly once. In integer notation for a validated 9-bit value, use `P(x) = (x & 508) | ((x & 1) << 1) | ((x & 2) >> 1)`. Its inverse is itself. Verify the result belongs to the new codebook.
3. For records where the entire legacy coordinate convention is permuted, apply P consistently to all states, anchors, targets and masks. The identity `P(x XOR c) = P(x) XOR P(c)` preserves the old path under relabeling. Recompute realm and orbit IDs from migrated states. Never blindly swap feature columns. For coordinates that already carry ASH-Model meanings, retain the raw observations and recompute all transitions and derived targets under the corrected masks.
4. Rebuild derived indices, orbit aggregates, classifications, training data, diagnostics and caches from the chosen interpretation. Bind every consumer to the same version and artifact hashes. Keep the old pipeline and old artifacts together for rollback. Mixed-version IDs alone cannot establish compatibility.
5. Verify all 16 masks and 8,192 transitions, then replay representative domain records with known meanings. Local tests do not validate a deployment or migrate stored data.

## Optional ASH-Model branch profile

APS topology stays structural. Apply this explicit profile only to an even-parity root when ASH-Model candidate states are required. The zero-based parent level is L. A C edge corresponds to action 0 and transition APS-TRANSITION-CW-00. The four generator ranks in message order are 14, 13, 11 and 09. A P edge maps to action + and selects rank at index L modulo 4. An N edge maps to action − and selects index (L + 1) modulo 4. Use the selected APS-TRANSITION-CW rank as the single XOR delta from parent to child. Default conditional weights are 1/2, 1/4 and 1/4 respectively. Multiply along a path. The accumulated codeword is relative to the original source. At depth four, 81 leaves map to 16 masks. Aggregate all paths that reach the same mask when computing a prior. A zero-root comparison is in `tools/product/tests/test_ash_alignment.py`.

The APS recovery policy chooses a reachable stable target under supplied operational context. ASH-Model bounded-distance decoding recovers a codeword or a state in a known affine orbit under a one-bit error assumption. These operations answer different questions.

## Historical 1.0 guidance

Downstream implementations should bind to versioned schemas, canonical data, and conformance corpus paths for each APS release.

For 1.0.0-rc.3, read the normative reconciliation in PUBLIC-SPECIFICATION-API.md. The existing core/algorithm/data behavior and rc.2 semantic diagnostic IDs remain unchanged. Blank explanations and multiline summaries were already semantically invalid; the machine schemas now reject them too. Bind regenerated product-version fields, checksums, schemas, and corpus to the new exact commit. Earlier module/invariant/registry clauses listed by the reconciliation are superseded only for those stated conflicts.

For 1.0.0-rc.2, acquire the exact tagged/integrated source commit in a new cache. Retain earlier commit caches and qualification evidence as immutable historical inputs. Rebind schema, corpus, index, and provenance together; do not rewrite rc.1 expected files in place.

Diagnostic builders must supply meaningful nonempty notes, required details (possibly `{}`), and occurrence metadata (possibly null), then compute the nine-field semantic identity specified in `specs/interfaces/diagnostic-schema.md`. The fourteen affected root-vector IDs change. Persisted rc.1 diagnostic IDs must remain identified as rc.1; they are not valid rc.2 identities. Recompute only when migrating the complete semantic record, preserving its old provenance separately. Serialize all record fields under the versioned transport wrapper and validate both schema and identity. Parent/root IDs and sequence describe causal placement separately from semantic identity.

Use the explicit safety-phase table for modern and retained legacy stage spellings. Operation labels have no invented total order. Qualify the new diagnostic chain/occurrence vectors in addition to standalone diagnostics. Confirmed containment breach must preserve a breach record and terminal halt record before returning SAFE_HALT. A prevented unauthorized write remains CONTAINED, preserves restrictions, and records its denial. Subsequent mutation/recovery calls after halt return the frozen snapshot without adding diagnostics.
