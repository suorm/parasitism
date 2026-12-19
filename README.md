# The Emergent Adversary

An independent computational research project on whether persistent,
specialized exploitation can evolve among autonomous agents that start with
the same behavioral architecture. It grew out of a NetLogo brood-parasitism
model first written around 2012.

The runnable scientific baseline contains preassigned hosts and parasites.
It lets us study their interactions and verify the simulation while we design
experiments on the emergence of roles.

The [research notebook](research/concepts/README.md) follows the survival
of a lineage even when its tactics change. The [roadmap](research/roadmap.md)
identifies the next measurement to build and why it matters.

## Run the model

Open [model/demo.nlogox](model/demo.nlogox) in **NetLogo 7.0.4**, keeping its
`.nls` files in the same directory. For a small run, set `init-var-num-nests`
to `100` and `init-parasite-percentage` to `10`, then click **setup** and
**go**. The left **go** button runs continuously; the right advances one tick.

To run both seeded BehaviorSpace suites on Windows, use PowerShell from the
repository root:

```powershell
.\scripts\run-regression.ps1
```

See the [verification guide](tests/README.md) for a comparison against the
tagged baseline and for the targeted lifecycle and plot checks.

## Explore the project

| Start here | What you'll find |
| --- | --- |
| [Contributing](CONTRIBUTING.md) | How to edit the research record and review a proposed change |
| [Research index](research/README.md) | The Nest Hypothesis, current questions, decisions and project history |
| [Word index](research/index.md) and [glossary](research/glossary.md) | Find a word across the repository or trace a project term to its meaning and source |
| [Research continuity](research/continuity.md) | How to record an idea, trace its evidence and resume work in a new session |
| [Prior art](research/literature/review.md) | A source-checked review, with the [open research gap](research/literature/research-gap.md) and [search record](research/literature/search-log.md) |
| [Model](model/README.md) | The runnable baseline and its [ODD description](model/ODD.md) |
| [Experiments](experiments/README.md) | Experimental protocols, treatments and reproducibility conventions |
| [Results](results/README.md) | Recorded verification and the location of generated run files |

Use the tag `scientific-baseline-v1` (`0b1f954`) as the corrected
experimental reference. [CHANGELOG.md](CHANGELOG.md) identifies earlier
checkpoints. See [CITATION.cff](CITATION.cff) for software attribution and
[AGENTS.md](AGENTS.md) for instructions to agents.
