# V001: Can we recover both replacements in one tick?

**Proposed verification for Phase 3.** This is the first acceptance case for
the [Behavioral Observatory](../research/concepts/C009-behavioral-observatory.md).
It exercises a possible baseline transition, not an observed hypothesis result.

## Why a population plot cannot answer

In [parasite-lay-egg](../model/parasite.nls), a selected nest can contain a
viable parasitic egg. The code changes the same turtle's breed, traits and
timer. A second bird can overwrite the first placement before the next
`tick`. Neither a final count nor the egg turtle's `who` gives its history.

## Minimum trace

Bind a run ID to model revision, NetLogo version, inputs, seed and recorder
version. For each placement retain the transition tick (setup is 0; events
in the update ending at tick `t` belong to `t`), scheduler phase, within-tick
sequence, layer, nest, egg turtle, new placement ID and predecessor if any.
Keep the initial layer unknown when it is unknown. Every replacement ends
the predecessor and starts a distinct placement, even with identical traits.
Hatching links the surviving placement to the new bird.

Record transitions in their actual order. Do not select actors again to
reconstruct the trace. Keep observer identities out of inherited state and
agent inputs. Extra randomized iteration, calls to `one-of` or creation of
observer turtles could perturb the process being observed.

## Positive fixture and counterexamples

At tick 0 give nest N a linked host egg X in `creation` with initial
placement `p0`. Keep the nest and a permissive parenting host alive
through tick 4. Disable mutation and tolerance drift. Give two mature
parasites N as their only linked, eligible site. For both, set the timer to
4, the reproductive interval to 5, maturity duration to 10 and the inherited
incubation duration to 1. Use distinct egg appearances so the offspring's
traits independently identify the final layer. Repeat with identical
appearances to check that identity never depends on similarity.

Run [the scheduler](../model/main.nls) as usual. Either actor can go first;
call the first A and the second B. This is the **expected** subsequence
for the update ending at tick 1, not output:

| Phase | Actor | Nest | Egg turtle | Replaces | Starts |
|---|---|---|---|---|---|
| parasites | A | N | X | p0 | p1 |
| parasites | B | N | X | p1 | p2 |

Require distinct actors, one egg at the end of tick 1, two ordered
transitions and one same-tick pair. The [replacement](../model/parasitic-egg.nls)
enters incubation on tick 2, advances its timer on tick 3 and hatches on
tick 4. Only `p2` and B get credit. The host's link to X cannot establish
parentage after the overwrite.

Test a single replacement, replacements at different nests, successive
ticks and repeated records for the same actor as negative examples for
this exact pair. Missing predecessor data must remain indeterminate.

## Acceptance

Compare matched recorder-off and recorder-on runs with the pre-change
revision. Require the [seeded tables and targeted checks](README.md) to
pass. In the fixture compare ordered agent identities, traits, links,
timers and a subsequent random draw in disposable workspaces. Compare
the simulation variables, excluding only the new observer data. Any
change to the simulated history or draw fails the check. Record the
trace, seeds, revision and deviations with the verification result.

The [ethogram](../research/concepts/C010-emergent-ethogram.md) can name
this pair. Testing a competition mechanism requires [E003](../experiments/protocols/competition.md);
the trace alone says nothing about either bird sensing the other.
