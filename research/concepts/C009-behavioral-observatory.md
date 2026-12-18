# C009: Behavioral Observatory

**Origin:** 2026-12-18, researcher: “What we're missing is an observability
framework that would notice certain interesting events that we've mentioned.”
The first measurement is specified in [V001](../../tests/placement-trace.md).

## Mechanism

1. **Event:** At a state transition, record who did what, to which entity,
   where, in what order and with what available information. Preserve
   failures and opportunities with no choice. A run manifest binds the
   stream to a revision, NetLogo version, settings and seed.
2. **Episode:** Join events by identity, relationship and time. Two successive
   replacements at one site can be invisible in the population counts.
3. **Phenomenon:** Estimate recurrence, costs and outcomes per opportunity
   across independent runs. Competing explanations belong with the analysis.

The agent proposed lightweight NetLogo recording, a bounded live view and
durable local event files for analysis in Python. Record facts once. Both a live
[interface](C012-research-interface.md) and retrospective [ethogram](C010-emergent-ethogram.md)
can use them. Keep true world state, what a bird could sense and the
observer's interpretation separate. Follow [0004](../decisions/0004-emergent-roles.md).

## How to tell

Audit within-tick order, missed events, duplicate events and observer effects
on the random stream. A forced example checks the instrument. Estimating
natural prevalence needs independent runs with appropriate opportunities.
The [temporal motif literature](../literature/review.md#detecting-and-naming-episodes)
suggests how to search the stream once its fidelity is established.

**Next:** On the Observatory branch, implement the V001 fixture and placement
identity first. Then link laying to [survival](C001-transgenerational-survival.md)
and learning to [construction](C002-architectural-ancestry.md).
