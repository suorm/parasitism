# E003: Competition for preferred sites

**Draft, unrun.** [H008](../../research/hypotheses.md#h008) tests
[preference-induced scarcity](../../research/concepts/C006-preference-induced-scarcity.md).
The question is whether the same preference fares differently when common
and when rare, even without rejection.

## Calibrate the observation

Suppose two birds each choose one uniformly random site independently from a
set of two. With `{1,2}` and `{3,4}` the chance of a shared choice is zero.
With `{1,2}` and `{2,3}` it is `1/4`; with identical sets it is `1/2`.
The [baseline](../../model/parasite.nls) can select **two** targets without
replacement. For independent uniform subsets of sizes `a` and `b` from
fixed sets of sizes `m` and `n`, each of the `k` shared sites has probability
`(a/m)(b/n)` of being chosen by both. The expected **number of shared
sites** is `k a b / (m n)` for nonempty sets. With the two-site sets above
and two choices each, the counts are exactly 0, 1 and 2. A replacement
leaves the egg viable for the next bird; reversing the order exchanges
which bird loses a placement. In this example each site has one egg.

These are hand calculations, not measured behavior. A null for changing
opportunities must preserve the actual number of placements, feasible sets
and event order. Keep zero-choice opportunities in the recruitment analysis.

## Intervention and control

Use paired worlds with equally abundant, equally productive site types.
Keep all recipients permissive. Hold a focal bird's traits and opportunities
fixed; exchange the proportions of rivals with each preference. Repeat with
the other focal preference. Match encounter schedules, access, capacity,
laying budgets and time remaining. Counterbalance order and site locations.
Record no-choice opportunities and what was feasible before each choice.

Compare the displacement rule to a counterfactual assay with each placement
evaluated independently at its chosen site under the same schedule and
care conditions. This removes interference without rewarding target changes.
Keep the assay separate from a population run where later choices can react
to earlier displacements.

## Outcomes and limits

Compare the rare-minus-common difference in recruitment to maturity per
scheduled focal opportunity, with and without interference. Record the
[replacement chain](../../tests/placement-trace.md), survival to hatching
and rejection separately. A difference in collisions without a recruitment
advantage would not support H008. Distinguish an order effect from a response
to a rival. A short assay cannot demonstrate inherited specialization.

Before a confirmatory run, fix frequency levels, independent replicate seeds,
the pairing and uncertainty analysis, treatment of incomplete cohorts and
extinction, minimum effect and observation horizon. Use separate seeds for
discovery and confirmation.
