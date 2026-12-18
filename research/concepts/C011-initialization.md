# C011: Initialization and natural sites

**Origin:** 2026-12-18, researcher on the GUI, defaults and naturally
suitable biomes. Starting with ancestral structures or mature builders
were other options. The agent proposed the following comparisons.

## Mechanism

The [saved baseline](../../model/ODD.md#5-initialization) starts with
10,000 single-egg nests on 22,500 patches, no adults, 9,999 host eggs and one
preassigned parasitic egg. Egg appearances are initially shared; nest vectors vary.
With nest-copy errors off, copying alone cannot introduce a new structure.
Tolerance initially spans the ten bits. At 100 mature ticks and a 75-tick
cycle a founder completing maturity has one scheduled opportunity at the
initial trait values. This constrains observations of repeated behavior.

For a future shared population, begin with eggs in natural sites with no
invented builders. Expose both cohorts and adults to comparable sensory
channels. An initial site is not evidence of exploitation. Vary initial
visible site cues and egg appearance independently:

| Working scenario | Egg appearance | Site structure |
|---|---|---|
| Genesis | Shared | Shared |
| Primordial diversity | Shared | Varied |
| Ancestral diversity | Varied | Shared |
| Open world | Varied | Varied |

These are proposed treatments, distinct from the existing genesis switch,
which also changes timing asymmetries. Shared features do not imply shared
ancestry. Hold patch layout, location, density, onset schedule and ongoing
variation rules matched. Vary [biome conditions](C003-environmental-imprinting.md)
separately. Removing an assigned breed currently [stops the run](../../model/main.nls).

## How to tell

Measure survival and divergence alongside exposure, branching and
extinction. Distinguish sorting of starting variants from new ones. A
30-tick cycle and separate 1% per-bit egg and construction error rates were
agent suggestions for pilots only. At ten independently mutated bits,
the baseline 5% per bit changes at least one with probability
`1 - 0.95^10 ≈ 0.401` per enabled attempt. Enabled tolerance drift is
sampled per mature tick.
Do not treat these as the same process or as empirical estimates.

**Next:** Specify common hatching offsets, an opportunity budget and a
population stopping rule before comparing shared-population starts.
Pilot population growth before selecting [interface defaults](C012-research-interface.md).
