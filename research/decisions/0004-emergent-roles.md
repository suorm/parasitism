# 0004: Shared population and observer-only roles

**Status:** Accepted research direction · **Recorded:** 2026-12-14

## Context

The baseline provides two fixed breeds. Same-species models have already
allowed a heritable proportion of parasitic eggs to vary. Both are useful
comparators for asking whether an explicit reproductive tactic is needed.

## Decision and rationale

Use a single bird population for the role-emergence experiment, with the
same behavioral architecture across individuals. Any label is an observer's
summary of events. It is never inherited and never changes an agent's
observations, actions, random draws or fitness. Agents may use local
information and acquire different traits; the recorder can know more
about relationships than any bird does.

Record who built and who occupied the nest, who laid each egg, which agent
provided care, rejection and reproductive outcomes. Attempted placement,
successful foreign care, independent reproduction, and mixed behavior are
distinct observations. Use enough opportunities to distinguish a stable
tactic from a single choice. Report the fractions or event counts alongside
any dynamic labels and keep individuals with too little evidence unclassified.

## Open design questions

Can the shared policy use only site conditions and local activity, with no
explicit propensity to parasitize and no representation of nest ownership?
The experiment may compare this stronger design with a direct-allocation
control. Construction, occupancy and care are distinct relations even if
the observer records all three. Using an unoccupied artifact does not
by itself exploit another agent's care.

See [H003](../hypotheses.md#h003), [H006](../hypotheses.md#h006)
and the [research gap](../literature/research-gap.md).
