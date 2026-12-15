# ASH-Model coordinate alignment in 2.0.0-dev.1

## What changed

The fourth generator is 100110001. Eight wire masks, the invariant-coordinate metadata, orbit memberships and affected derived data were regenerated. The eighth displayed bit is invariant. The ninth bit is active. Diagnostics referring to example masks now carry the correct mask and derived identities. The 2.0 regression suite checks exact tables, transitions, orbit memberships and a branch profile.

## Why

The supplied 1.0.0-rc.3 mask set and ASH-Model 1.1.0 disagree on the two low-order bits. Their codes are isomorphic. Fixed coordinate meanings make the permutation observable.

## Baseline preservation statement

The first three generators and all nine raw state positions retain their meanings. The translation subgroup changes incompatibly. Keep historical artifacts under the previous version and recompute derived indexes. Recheck against ASH-Model 1.1.0 and the frozen 1.0 baseline at commit 38d24a4253aac8d1fcc8ed9fc30209e4368c3c6a before adopting.
