# C012: An interface for following a lineage

**Origin:** 2026-12-18, researcher asked what the GUI and initialization
mean. The agent proposed following an ordinary founder through its family
and rearing history.

## Mechanism

Keep the verified reference, the [small demonstration](../../README.md#run-the-model)
and future [research scenarios](C011-initialization.md) distinct. Show
the seed as a number, initial egg counts after truncation, density, effective
tolerances and scheduled opportunities before setup. For example, 100 nests
at 0.01% produces zero parasitic eggs and immediate termination. Reducing
the population on the same grid also changes encounter rates.

Put setup, run/pause, step, next event, restore settings and the stop reason
near the world. Distinguish settings applied at setup, live mutation switches
and display controls. Provide population, trait and diversity views with
units and scales. Event filters should bookmark the evidence and pause only
at a complete tick boundary.

## How to tell

Let the observer follow a selected founder through [descent](C001-transgenerational-survival.md)
or [developmental sources](C002-architectural-ancestry.md). Show generation
depth, extinctions, phenotype, learned cues, opportunities and outcomes.
Overlay lifecycle, ancestry, phenotype, behavior and environmental layers
only where recorded. Color similarity is no proof of descent. Check that
changing the focus, overlays or playback speed preserves the same seeded
history. Use the [baseline description](../../model/ODD.md) to identify
what can already be shown.

**Revisit when:** [Ordered placement recording](C009-behavioral-observatory.md)
passes verification. Prototype a preview and drill-down into one displacement
before attempting a full redesign in NetLogo.
