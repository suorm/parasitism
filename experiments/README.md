# Scientific experiments

This directory holds experiment designs and, when implemented, their
executable BehaviorSpace configurations. [tests/](../tests/README.md) covers
regressions for the current model.

| Protocol | Hypotheses | Status |
| --- | --- | --- |
| [Attention and developmental imprinting](protocols/attention-and-imprinting.md) | [H001](../research/hypotheses.md#h001), [H002](../research/hypotheses.md#h002), [H006](../research/hypotheses.md#h006) | Draft; requires recognition variants and event logging |

## Record a run

Following [ODD's experiment-reporting guidance](https://jasss.org/23/2/7/S7-ODD.pdf),
specify the hypothesis, treatments, controls, settings, seeds, stopping
conditions, measurements and analysis before running a confirmatory test.
Link the protocol to the exact model revision. Record exploration as
exploration, including any resulting changes to the protocol.

Store generated output under `results/runs/` or a specified local run directory.
Keep the code, configurations and results summaries in Git. Link summaries to
the output files and reproduction command; list deviations and extinctions
and report uncertainty across independent simulation runs.
