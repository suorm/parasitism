# parasitism

A thing I made before GANs even were a thing, around 2012.

In essense, this is a toy model of a phenomenological evolutionary emergence of advanced & persistent threats, also known as the nest hypothesis.

A set of obligate parasites enters in an evolutionary arms race with a set of possible hosts.

These two sets are against each other, as they hone their ability to identify and imprint on artifacts of the environment.

Each parasite, if it passes the filters of the hosts, converges unknowingly to a very small subset of kind of hosts that can only be identified by the uniqueness of their secondary phenotypic characterists -- or their extended phenotype.

The fact that this happens in Nature is simply extraordinary.

## Run the model

Open `demo.nlogox` in NetLogo 7.0.4 with the `.nls` files in the same directory.
For a quick run, set `init-var-num-nests` to `100` and
`init-parasite-percentage` to `10`, then select **setup** and **go**.
The left **go** button runs continuously; the right one advances one tick.

The original NetLogo 5.3 model and its source files are preserved at the local
Git tag `legacy-netlogo-5.3`.

## Scientific baseline

Adults learn the occupation and deterioration times from their natal nest.
Juveniles die if that nest is lost before learning ends. Adults caring for a
clutch can breed again after their nest or viable egg is lost. A parasite can
replace either kind of viable egg. Hatched and rejected eggs are excluded from
both parental care and parasitism.

Incubation and maturity last at least one tick, and reproduction intervals are
at least two ticks. The initial tolerance setting is capped separately by the
egg feature count for hosts and the nest feature count for parasites. In
`genesis-mode-switch` mode, eggs start together and parasites retain a one-tick
longer initial reproduction interval. Asynchronous mode retains the original
normal-based host and uniform parasite incubation offsets.

When importing a Phase 0 world, NetLogo may warn that it ignores the saved nest
ID belief and cached egg count. Parental care and parasitism now use the live
nest and egg links.

## Headless smoke check

From the directory containing `demo.nlogox`, run this in PowerShell:

```powershell
$netlogo = 'C:\Program Files\NetLogo 7.0.4\NetLogo_Console.exe'
& $netlogo --headless --model demo.nlogox --setup-file experiments/regression.xml `
  --experiment phase-0-smoke --threads 1 --update-plots `
  --table "$env:TEMP\parasitism-phase-0-smoke.csv"
```

The six runs cover synchronized genesis with mutation disabled and asynchronous
genesis with mutation enabled, each using seeds `0`, `1`, and `42`. They start
with 90 host eggs and 10 parasitic eggs and record population, lifecycle, and
link counts through tick 145. In the synchronized runs, the first adults hatch
at tick 22, reach maturity at tick 43, and hosts first lay eggs at tick 118.

Use `--experiment phase-1-edge-cases` with a separate output file to check
mutation at trait limits, diversity for singletons, and extinction. The
two-nest cases with one lineage absent finish at tick 0. With one egg of each
breed, the final extinction row is measured at tick 9. BehaviorSpace experiments
use `advance-one-tick` for **Go commands** and `simulation-finished?` for the
**Stop condition**, so the last state is measured before the experiment stops.
