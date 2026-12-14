# 0003: Evolved attention as the primary treatment

**Status:** Accepted research direction · **Recorded:** 2026-12-14

## Context

If the researcher specifies which observed features matter, the model can
study learned preferences but cannot show whether evolution discovers useful
cues. The world still needs explicit rules that determine outcomes.

## Decision and rationale

Use inherited, mutable feature masks as the main treatment. Retain a
researcher-fixed mask as an explicit control; use a fixed-random mask to
estimate performance from arbitrary attention. Across these treatments
hold the feature budget, observations, learning rule and action costs
equal. Keep full-input Hamming recognition as a reference outside the
capacity-matched comparison.

Allow the world and other agents' behavior to determine which cues predict
success. A known informative/distractor cue world is useful for calibration,
provided it is identified as a separate treatment.

## Consequences

The first proposed test varies searcher attention while holding the rest of
the ecology matched. Compare evolved attentional choices on held-out
encounters, and perturb selected versus unselected cues. See
[H002](../hypotheses.md#h002) and the [draft protocol](../../experiments/protocols/attention-and-imprinting.md).
