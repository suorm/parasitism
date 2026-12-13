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
