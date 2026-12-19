# Research and implementation roadmap

## Current checkpoint

The [verified](../results/README.md) reference is `scientific-baseline-v1`
(`0b1f954`). The compendium (`01a4f8a`) and original GitHub history were
joined at `b5f89ca`. The [executable baseline](../model/ODD.md) assigns
roles. The [research log](research-log.md) records milestone outcomes.

**Phase 2, research architecture.** The researcher merged
[PR #4](https://github.com/suorm/parasitism/pull/4) at `91796c1` after the
[cold-start check](continuity.md#cold-start-test) passed.
Use the [contributor guide](../CONTRIBUTING.md) for subsequent changes
to the notebook and model.

**Next model implementation: Phase 3, `feat/behavioral-observatory`.** Begin
with [V001](../tests/placement-trace.md). Capture both replacements of
one egg in one tick, distinguish the two layers and verify the outcome,
with and without recording. This is possible in the current model and
could disappear when egg handling changes. Then extend event coverage to
parentage, learning source, feasible opportunities and outcomes. Only
report care where a model actually implements it.

## Agreed sequence after the Observatory

[Decision 0006](decisions/0006-research-continuity.md) explains the revised
numbering. Work one branch at a time; review before merging. The sequence
sets priorities. A treatment below still needs a design and verification.

| Phase | Work | Evidence to advance |
|---|---|---|
| 4. Technical refactors | `refactor/extract-utils-and-dry`, `refactor/state-machine-dispatch`, `refactor/genome-and-inheritance`, then `perf/diversity-and-memory-leaks` | Preserve random draws, scheduling, supported inputs, older worlds and measured scale. Compare seeded trajectories and ordered events. Profile before optimizing. |
| 5. Research interface | `feat/research-interface`: [preview and inspect](concepts/C012-research-interface.md) only the scenarios and observations available in that model. | Switching views preserves the trajectory. Previews match setup and show why a run stops. |
| 6. Ecology | Start with `fix/egg-rejection-and-abandonment`. Separate changes to [egg identity and care](concepts/C013-reproduction-and-care.md), opportunities, costs and [natural sites](concepts/C011-initialization.md). | Explain each behavioral change against its own pre-change reference. Demonstrate the fate of both eggs. |
| 7. Shared population | `feat/unified-bird-population`: shared capabilities, [developmental cues](concepts/C003-environmental-imprinting.md), choice and feedback. | No assigned adversarial identity. Observer labels cannot affect policy or inheritance. Compare with assigned-role controls. |
| 8. Computational ethology | `feat/behavioral-discovery`: [discover and name patterns](concepts/C010-emergent-ethogram.md) across runs. | Recover supporting traces and counterexamples. Test frozen detectors on independent seeds against opportunity-matched alternatives. |
| 9. Experiments and publication | Use `feat/emergent-specialization` and separate interventions for [hypothesis tests](../experiments/README.md). | Trace claims to protocols, revisions, seed grids, runs and analyses. Include null results and failures. |

The learning mechanism can first be calibrated in an assigned-role ecology.
That would test recognition and targeting before changing how roles arise.
It would not test within-population emergence. Defer
[appraisal](concepts/C007-affective-deliberation.md) and
[temperament](concepts/C008-evolution-of-temperament.md) until their simpler
controls are available. [Prospecting](concepts/C014-prospecting.md),
[recombination](concepts/C015-inheritance.md) and
[signaling](concepts/C016-signaling.md) have separate prerequisites.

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
