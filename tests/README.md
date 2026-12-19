# Simulation verification

Run these checks with **NetLogo 7.0.4**. They verify the model and its
measurements; scientific interventions are documented in
[experiments/](../experiments/README.md).

## Research continuity

After staging the intended files, run `python scripts/check-research.py`
from the repository root (Git and Python 3.9+, no extra packages). It
checks the **Git index**, including on a clean checkout. Use inline links
to files and simple unique headings for local anchors. It checks those
targets, registered concept IDs, origin and follow-up fields, concept and
hypothesis links back to questions, and protocol IDs and hypotheses. Follow
the [milestone audit](../research/continuity.md#milestone-audit) to check
meaning and coverage.

[V001](placement-trace.md) specifies future Observatory verification.
The runnable NetLogo suites below cover the current baseline.

### Word index

`python scripts/check-research.py` includes `python scripts/build-index.py --check`.
The latter compares a fresh calculation against the staged Markdown tables.
It fails on missing, extra or outdated pages. Follow the
[staging instructions](../CONTRIBUTING.md#make-each-commit-reviewable)
to rebuild them. The checker also validates local paths and Markdown
headings. For a line link into code, compare the target with the matching
source in `python scripts/build-index.py --find parasite-lay-egg`.

When changing the builder, run `python tests/test-word-index.py -v`.
It creates temporary Git repositories to check counts across source types,
Unicode forms, definitions and wrapped phrases. One case changes a staged
source and verifies that rebuilding without staging the pages still fails.

## Seeded BehaviorSpace suites

Run from the repository root in Windows PowerShell:

```powershell
.\scripts\run-regression.ps1
.\scripts\run-regression.ps1 -CompareBaseline
```

The second command also extracts `scientific-baseline-v1` from local Git
into the run folder and compares both complete tables, omitting the model
path and generation timestamp. It uses the old file paths inside the
extracted tag, so it works without checking out another branch.

The default launcher is `C:\Program Files\NetLogo 7.0.4\NetLogo_Console.exe`.
Use `-NetLogoExe` for another installation and `-OutputDirectory` for a new
output folder of your choice. The default output location is under
`results/runs/`. Keep `--threads 1` and `--update-plots` when reproducing
the comparison. On other platforms, run the same experiments through the
[NetLogo 7.0.4 BehaviorSpace command line](https://docs.netlogo.org/7.0.4/behaviorspace)
using [the model](../model/demo.nlogox) and [this setup file](regression.xml).

| Suite | Coverage |
| --- | --- |
| `phase-0-smoke` | Six 100-nest runs: seeds `0`, `1`, and `42` in synchronized genesis with mutation disabled and asynchronous genesis with mutation `0.05`. Each starts with 90 host eggs and 10 parasitic eggs and records population, state and link counts through tick 145. In the synchronized runs, the first birds hatch at tick 22, reach maturity at tick 43, and hosts first lay at tick 118. |
| `phase-1-edge-cases` | Four runs at seed `42`, with mutation enabled and short life cycles. Covers immediate absence of either breed, extinction after both breeds start, and asynchronous initialization with diversity and trait-bound reporters. The single-breed cases finish at tick 0 and the synchronized two-breed case finishes at tick 9. |

The XML specifies the complete settings. Both suites use `advance-one-tick`
and `simulation-finished?`, so terminal states are reported at their actual
tick. The [results record](../results/README.md) contains the verification
outcome.

## Targeted lifecycle and plot checks

[Phase1Smoke.java](Phase1Smoke.java) uses the NetLogo headless workspace and
the Java runtime bundled with the Windows installation. From the repository
root:

```powershell
$netLogoHome = 'C:\Program Files\NetLogo 7.0.4'
& "$netLogoHome\runtime\bin\java.exe" '-Djava.awt.headless=true' '-Dfile.encoding=UTF-8' `
  -cp "$netLogoHome\app\netlogo-7.0.4.jar" .\tests\Phase1Smoke.java .\model\demo.nlogox
```

This checks widget compilation, learned durations, inheritance and bounds,
nest loss and orphan mortality, which eggs may hatch or be parasitized,
validation on setup, and initial and terminal plot coordinates. An assertion
failure exits with an error message.
