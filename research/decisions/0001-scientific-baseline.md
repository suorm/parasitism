# 0001: Preserve the scientific baseline

**Status:** Accepted · **Recorded:** 2026-12-14

## Context

The original model was written for NetLogo 5.3. Migration and bug fixes were
separate work: migration established a runnable 7.0.4 reference, and Phase 1
corrected model logic. The original environment is unavailable for a
cross-version trajectory comparison.

## Decision and rationale

Preserve `legacy-netlogo-5.3` (`420920c`), `baseline-netlogo-7.0.4`
(`aa4c297`) and `scientific-baseline-v1` (`0b1f954`) as separate annotated
checkpoints. Use the corrected baseline for comparisons. Preserve the
genesis timing asymmetries and orphan mortality. Technical changes can then
be tested for trajectory equivalence while ecological changes have an
identifiable starting point.

## Consequences

Use the [seeded tests](../../tests/README.md) and
[ODD description](../../model/ODD.md) to verify behavior-preserving work.
Record metric changes for intentional scientific interventions. Diversity
continues to use `[0, L]` for feature length `L`; a normalized reporter
requires a separate decision and a labeled scale.
