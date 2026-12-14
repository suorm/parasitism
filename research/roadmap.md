# Research and implementation roadmap

## Current checkpoint

Phases 1 and 1.5 are merged into `master`. The corrected scientific baseline
is `scientific-baseline-v1` (`0b1f954`); the compendium refactor is `01a4f8a`.
The [verification record](../results/README.md) compares the relocated model
with the tagged baseline. The next research decision is how to sequence
the ecological changes and the remaining technical refactors.

## Previously agreed technical phases

| Phase | Branch | Goal |
| --- | --- | --- |
| 2 | `refactor/extract-utils-and-dry` | Share Hamming distance, similarity checks, movement and bounded mutation where existing semantics agree. Preserve draw order and boundary behavior. |
| 3 | `refactor/state-machine-dispatch` | Simplify state dispatch and remove redundant state assignments without changing the order of agent actions. |
| 4 | `refactor/genome-and-inheritance` | Consolidate inheritance into a readable trait representation compatible with existing model states. The older `carefully` fallback for target selection was already removed in Phase 1. |
| 5 | `perf/diversity-and-memory-leaks` | Measure diversity computation and repeated nest-link work before optimizing them. Preserve the observed scale and compare seeded trajectories after changes. |
| 6 | Research branches | Test the research hypotheses with documented model variants and preregistered or date-stamped protocols. Learning, recombination and more elaborate defenses are separate interventions. |

## Candidate ecological sequence

The following branches were proposed in discussion. Their ordering relative
to the technical phases remains open.

1. `fix/egg-rejection-and-abandonment`: give the two eggs separate identities
   and distinguish egg ejection, continued care, and abandonment. Test whether
   ejection lets the host's own offspring survive. Decide whether an accepted
   foreign egg competes with the host offspring or whether the parasite can
   subsequently evict it. Treat this as a scientific behavior change.
2. `feat/behavioral-observatory`: record parentage, care, reproductive
   opportunities, choices and outcomes before defining role statistics.
3. `feat/unified-bird-population`: implement the agreed shared population and
   verify that observer labels have no behavioral effect.
4. `feat/emergent-specialization`: use the
   [attention and imprinting protocol](../experiments/protocols/attention-and-imprinting.md)
   and its controls to test persistent, lineage-specific success.

The learning mechanism can first be calibrated in an assigned-role ecology.
That would test recognition and targeting before changing how roles arise.
It would not test within-population emergence.

## Decisions that affect the next scientific branch

- **Eggs after laying.** Is the smallest experiment coexistence with a care
  or resource cost, or does it include later chick eviction? Is abandonment
  after ejection a fixed probability for calibration or a response to the
  remaining clutch? The illustrative 90% continued care / 10% abandonment
  split was a placeholder.
- **Care and opportunity.** What amount of care determines viability? The
  baseline requires a nest link, so removing its host's link leaves incubation
  unchanged. The defaults also allow only one initially scheduled breeding
  opportunity. The research model needs enough opportunities to measure
  repeated choice and the cost of abandoning a nest.
- **Decision inputs.** Does an agent ever need an ownership signal, or are
  structure, conditions, local activity and the agent's own history sufficient?
  See [decision 0004](decisions/0004-emergent-roles.md).
- **Diversity and prior art.** Keep `[0, L]` reporters as the baseline for
  now. Review the [remaining literature uncertainties](literature/search-log.md#unresolved-checks)
  before asserting methodological priority.
