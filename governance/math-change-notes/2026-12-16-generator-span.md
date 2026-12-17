# Generator independence in the nine-bit code

## What changed

The specification gives the expansions of both reference vectors in the four
basis generators. A regression test reconstructs the code from the printed
generators and checks both expansions, all weights and all pairwise distances.

## Why

Over F2, two distinct nonzero vectors are independent as a pair. Adding
`g5` and `g6` to the basis leaves the rank unchanged because each is
already in its span.

## Baseline preservation statement

The doubly even [9, 4, 4] code, all 16 masks, 32 orbits and 8,192 transitions
are unchanged from 72b0a4e. Only the codeword specification digest changes
in the regression lock.
