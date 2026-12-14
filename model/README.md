# NetLogo model

[demo.nlogox](demo.nlogox) is the runnable NetLogo 7.0.4 model. Open it with
the includes beside it. The [ODD description](ODD.md) maps the implemented
rules to the source files and explains the baseline's assumptions.

| Code | Responsibility |
| --- | --- |
| [initialization.nls](initialization.nls), [globals.nls](globals.nls) | Setup, seeded initial conditions and parameters |
| [main.nls](main.nls) | Tick order, lifecycle dispatch and stopping conditions |
| [nest.nls](nest.nls), [egg.nls](egg.nls), [parasitic-egg.nls](parasitic-egg.nls) | Nest and egg lifecycles, hatching and removal |
| [host.nls](host.nls), [parasite.nls](parasite.nls) | Bird lifecycles, learning, movement, reproduction and recognition |
| [nest-egg-link.nls](nest-egg-link.nls), [nest-host-link.nls](nest-host-link.nls), [nest-parasite-link.nls](nest-parasite-link.nls), [host-egg-link.nls](host-egg-link.nls) | Link breed declarations |

`scientific-baseline-v1` is the corrected model reference. The older
`baseline-netlogo-7.0.4` and `legacy-netlogo-5.3` tags retain their original
layout. When importing a Phase 0 world, NetLogo may warn that it ignores the
saved nest-ID belief and cached egg count. Parental behavior and parasitism now
use live links. See [tests/README.md](../tests/README.md) for reproduction and
verification.
