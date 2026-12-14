# 0002: Learn nest structure and local conditions

**Status:** Accepted research direction · **Recorded:** 2026-12-14

## Context

An animal can recognize a nest resembling one it might once have made even
if it rarely or never constructs one. We considered whether recognition
could arise from a partially functional construction routine. The selected
explanation is direct developmental learning from nest structure and local
environmental conditions.

## Decision and rationale

Separate inherited sensory connections, early familiarity and revisable
adult site memories. Use two stages: visible structure gates approach; close
inspection then checks remembered environmental cues. Keep what the agent
can assess separate from actual reproductive suitability. The proposal
allows recognition and construction to vary independently and gives the
observer a way to distinguish a familiar-looking nest from a suitable one.

For a minimal learner, encode each observed bit `b` as `x = 2b − 1`. An
initially zero prototype has `K ≥ 1` attended inputs per stage. For complete
observations during the sensitive period, observation `t` updates each
weight by `w[i] ← w[i] + (x[i] − w[i])/t`, starting at `t = 1`. Afterwards
the update rate is zero. Familiarity is `(1 + dot(w, x)/K)/2`.

For example, `1010, 1011, 1010, 1011` produce `[1, −1, 1, 0]`. An unstable
feature can contribute little to familiarity; a stable feature can still
be irrelevant to survival. With identical, noiseless observations and
all bits attended, the score equals `1 − Hamming distance/K`.

## Consequences

Use the exact equivalence as a calibration check, introduce informative
variation before testing the benefit of imprinting, and keep the learned
template out of inherited state. The [literature review](../literature/review.md#learned-targeting-and-inherited-appearance)
distinguishes empirical habitat and foster-species learning from this
proposed nest-level mechanism. See [H001](../hypotheses.md#h001) and
[H005](../hypotheses.md#h005).
