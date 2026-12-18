# E001: Attention and developmental imprinting

- **Status:** Proposed. No hypothesis runs have been made.
- **Hypotheses:** [H001](../../research/hypotheses.md#h001),
  [H002](../../research/hypotheses.md#h002) and
  [H006](../../research/hypotheses.md#h006).

## Mechanism

Test whether early familiarity and inherited sensory attention can align
with inherited egg appearance to improve reproductive outcomes.
[Decision 0002](../../research/decisions/0002-developmental-imprinting.md)
specifies the prototype learner and the two sequential observations:
visible structure determines whether a bird approaches, then an inspection
reveals local conditions. In the calibration comparison, matched adult
behavior and nest dynamics isolate learning from the emergence of roles.

## Treatments and controls

| Comparison | Intervention | What it tests |
| --- | --- | --- |
| Calibration | Give the full-input learner stable observations, then allow informative cues and distractors to vary. | Under stable inputs it must reproduce the normalized Hamming score. Variation is needed for a learning benefit. |
| Attention | Evolved mask versus researcher-fixed and random-fixed masks. | Whether selection finds useful cues under the same sensory and inspection budgets. |
| Development | Own natal template versus reassignment within comparable cohorts. | Whether experienced nest features contribute information beyond the inherited egg phenotype. |
| Alignment | Permute egg appearances among comparable egg-laying individuals in a frozen evaluation; hold the chosen nests and all other traits fixed. | Whether actual pairings of inherited egg appearance and learned targeting add value beyond generally favorable target choice. |

Hold observation opportunities, total attended features, update rules and
search costs equal in the primary attention comparison. A calibration world
can specify informative features deliberately. In the research world, their
predictive value should depend on environmental and social dynamics. A
same-budget, single-stage policy can test whether staging itself contributes.
Use a randomized feasible choice, and test perturbation of frequently
attended cues against equally many unattended cues.

## Measurement and analysis

Log each agent's ancestry, developmental template and mask, feasible sites,
approaches, inspections, choice and laying; then log rejection, incubation,
hatching, care and recruitment to maturity. Track costs and the original
egg's fate where implemented. Preserve a feasible candidate set before
each recognition gate so that filtering and preference can be distinguished.

- **Preference:** deviation of visits or placements from available
  opportunities. Report approaches as well as placements.
- **Targeting advantage:** the difference between acceptance of the same
  egg at the chosen site and its mean acceptance across other feasible sites
  at that decision time, estimated in a matched, frozen evaluation. Report
  the number of cases with no comparable alternative separately.
- **Coordination advantage:** observed targeting advantage minus its mean
  after egg-appearance shuffles within comparable strata, retaining the
  same choices and alternatives. The corresponding memory swap can separately
  break natal experience and change choices.
- **Specialization:** lineage-by-recipient interactions in held-out
  acceptance and offspring recruitment after accounting for accessibility,
  timing and general permissiveness. Compare an interaction matrix with
  its opportunity-preserving null; mutual information is a descriptive
  measure of association and benefits from the same null.
- **Persistence:** continued specialization among descendants across
  generations. Track separate origins and transitions as well as active
  lineage sizes.

Make the primary acceptance comparison at fixed encounter conditions;
use recruitment to check whether the advantage matters beyond rejection.
Score both under held-out sites, and report variation over independent seeds,
including extinctions and runs with no reproductive opportunity. A pattern
limited to attention to familiar sites does not establish a fitness
benefit. A broad preference for the same permissive recipients does not
establish lineage-specific specialization.

## Before a confirmatory run

Specify the model revision, observation noise and placement rules, feature
budgets, seed grid, replicate count, horizon, holdout and shuffle strata,
minimum usable opportunities, and the effect criterion for each hypothesis.
Pilot runs will inform these choices. Longer-term coevolution claims need
time-shifted or frozen-opponent comparisons as separate tests.
