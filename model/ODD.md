# ODD: scientific baseline

This description applies to `scientific-baseline-v1` (`0b1f954`) and its
relocated NetLogo 7.0.4 implementation. It follows Grimm et al.'s
[Overview, Design concepts and Details protocol](https://doi.org/10.18564/jasss.4259).
The [research record](../research/README.md) describes proposed extensions.

## Overview

### 1. Purpose and patterns

The model explores how populations of simulated hosts and brood parasites
interact through natal nest learning, nest choice, egg appearance and egg
rejection. Hosts and parasites are specified breeds. The baseline can
illustrate population and trait dynamics between those breeds; a test of
emergent reproductive roles requires a different initialization and policy.

The verification patterns are life-cycle transitions, loss of a breed,
population and link trajectories for fixed seeds, and the behavior of plot
and diversity reporters at small population sizes. These are software
verification targets. No field data or empirical calibration targets are
specified for the baseline.

### 2. Entities, state variables and scales

| Entity | State relevant to decisions |
| --- | --- |
| Patches | A 150 × 150 grid with wrapping in both axes. Coordinates are in patch units; patches have no evolving habitat state. |
| Nests | Location, binary nest-type vector, state and timer, occupation and deterioration durations, and links to eggs and birds. |
| Eggs and parasitic eggs | Egg-appearance vector, state, timer, incubation duration, copied parental traits and a nest link. Host eggs laid by a host are initially linked to that host as well. |
| Hosts | Position and heading, lifecycle state and timer, movement and reproductive traits, parenting flag, learned natal nest type and durations, and a learned egg template. |
| Parasites | The shared kinds of lifecycle, movement, reproductive and natal-nest variables, plus field-of-view radius and angle and links to discovered nests. |

Time advances in ticks. Tick durations, patch distances and bitstrings have no
particular correspondence to physical avian measurements. A link can represent
the current nest of a host, a natal site or remembered site for a parasite, or
an egg association, depending on its breed. An individual turtle ID alone does
not encode its ancestral lineage.

### 3. Process overview and scheduling

[main.nls](main.nls) runs `go-nests`, `go-eggs`, `go-hosts`,
`go-parasitic-eggs`, and `go-parasites` in that order, then advances the tick.
Each `ask` runs its current agentset in NetLogo's randomized order. Eggs can
hatch birds that enter their breed's turn on the same tick; a parasite laying
near the end of the tick acts after the host check for that tick.

Interactive `go` checks `simulation-finished?` before the next tick.
Termination occurs when either role has neither birds nor eggs, either bird
population reaches 20,000, or the simulation reaches 100,000 ticks. Regression
experiments call `advance-one-tick` and use the same reporter as the
BehaviorSpace stop condition to measure the terminal state.

## Design concepts

### 4. Design concepts

- **Basic principles and emergence.** Local events determine who reproduces
  and which traits persist. Breed identity and the two reproductive tactics are
  fixed by the model. Population trajectories and trait distributions can
  emerge from their interaction.
- **Adaptation, objectives and learning.** Offspring receive the reproductive
  parent's traits through eggs; switches enable mutations. Juveniles copy nest
  characteristics at the end of learning. Hosts also copy an egg template when
  they lay. Behavior follows timing, movement, and similarity rules.
- **Prediction and sensing.** Parasites detect nests within a vision cone when
  moving, store links, and later query those nests remotely for suitability.
  Their search uses no explicit planning horizon, site memory decay, or staged
  inspection. Hosts compare an egg's appearance with their own template.
- **Interaction and collectives.** Hosts and parasites interact through linked
  nests and eggs. The model has no group policy, mating, or explicit
  provisioning. Incubation depends on a nest link and egg state.
- **Stochasticity.** The seed determines NetLogo random draws for initial
  placement, traits, timing offsets, event ordering, movement, selection of
  eligible nests, and mutation.
- **Observation.** Plots and [BehaviorSpace reporters](../tests/regression.xml)
  track population, trait means, diversity, lifecycle states and links.
  Diversity reporters return zero below two members; otherwise they divide
  the sum of unordered pairwise Hamming distances by `floor(N² / 4)`.
  The resulting range is `[0, L]` for feature length `L`.

## Details

### 5. Initialization

[initialization.nls](initialization.nls) validates parameter ranges, clears the
world, sets `random-seed`, and places one nest on each of a random subset of
distinct patches. Nests have independently sampled binary feature vectors.
Each nest gets one egg, with a single shared appearance vector across all
initial eggs. A randomly selected subset, with size truncated from the
configured percentage, becomes parasitic eggs. The initial birds are
represented by eggs; no adults are created at setup. `reset-ticks` initializes
the tick counter and plots.

With `genesis-mode-switch` on, eggs start at zero in the creation state and the
initial parasite reproduction interval is one tick longer than the host
interval. With it off, eggs start in incubation: host offsets are
`floor(abs(normal(T/2, T/4)))` and parasite offsets are sampled uniformly from
integers `0` through `T - 1`, where `T` is the initial incubation duration.

Saved defaults include seed `0`, asynchronous genesis, 10,000 nests,
0.01% parasitic eggs (one egg), 10 bits each for nests and eggs, incubation of
20 ticks, learning of 20 ticks, maturity duration of 100 ticks, and a
reproduction interval of 75 ticks. Initial tolerance is `10`, capped by egg
feature length for hosts and nest feature length for parasites. The default
therefore permits every Hamming match at setup. The widget values in
[demo.nlogox](demo.nlogox) and the [regression configuration](../tests/regression.xml)
specify the exact settings used.

### 6. Input data

The baseline loads no external ecological dataset. The native model holds the
widget values, world dimensions and plot settings. BehaviorSpace configurations
override selected inputs. NetLogo world imports can restore a saved simulated
state; see the [compatibility note](README.md).

### 7. Submodels

- **Nest lifecycle** ([nest.nls](nest.nls)). A nest progresses through
  creation, occupation, deterioration and destruction. The configured
  durations apply to occupation and deterioration. Destruction removes the
  nest and eggs linked to it. Learning juveniles reset linked nest timers.
- **Egg lifecycle** ([egg.nls](egg.nls), [parasitic-egg.nls](parasitic-egg.nls)).
  Eggs without nest links die. Linked eggs proceed through creation and
  incubation to hatch the corresponding bird breed at the nest. A hatched
  or rejected egg is marked `destruction`; care and parasitism consider only
  eggs in creation or incubation states.
- **Development and mortality** ([host.nls](host.nls), [parasite.nls](parasite.nls)).
  At creation and during learning a bird requires its natal nest link.
  At the learning-to-maturity transition it copies the first linked natal
  nest's feature vector and both duration values. After maturity it enters a
  configurable death phase, slowing and turning less before removal.
- **Host reproduction and rejection** ([host.nls](host.nls)). On a
  reproductive interval, a host with no active parenting abandons existing
  nest links, builds at its position from its learned nest properties,
  lays an egg, and learns the egg's appearance. A parenting host
  marks any linked nest's viable egg for removal when it exceeds the
  host's Hamming tolerance. It returns to nonparenting when no linked nest
  has viable eggs. Losing the host link alone does not stop incubation.
- **Parasite search and laying** ([parasite.nls](parasite.nls)). Between
  laying attempts, a parasite walks randomly and links to nests in its
  cone of vision. At a reproductive interval it samples up to two
  linked nests containing viable eggs and within Hamming tolerance of
  its natal-nest template. Every viable egg in the chosen nests becomes
  a parasitic egg with the parent's traits and a reset timer. This is
  replacement; a rejected replacement leaves no original egg to rescue.
- **Inheritance and variation** ([host.nls](host.nls), [parasite.nls](parasite.nls)).
  Laying can mutate the parent's egg and life-history traits before they are
  copied to the egg. Offspring receive those values at hatching. Enabled
  bit mutations flip independently; enabled scalar mutations generally take
  bounded unit steps. Adult tolerances can take their own bounded random
  walks. Host nest-template mutation at construction is a separate
  switch. There is no recombination.
