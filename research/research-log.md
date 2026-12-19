# Research log

## 2026-12-19 — Find a word and recover its meaning

The researcher merged [PR #8](https://github.com/suorm/parasitism/pull/8)
at `0ca2dd3`. The notes on [agency](concepts/C017-agency.md) and
[*gentes*](concepts/C018-gentes.md) entered the record as open questions.
The researcher then chose [repository-wide vocabulary](decisions/0008-repository-vocabulary.md)
for [issue #9](https://github.com/suorm/parasitism/issues/9).

**Retrieval check.** A reader starting with *gentes* can find the plural
in the title and the researcher's answer in C018, and twice in the
historical handoff. The [word index](index.md) counts the singular
separately. The [glossary](glossary.md#gens-and-gentes) connects the two
forms and points back to the question of continuity. Neither count
settles whether a capacity to specialize can persist unexpressed.

The agent found that a first match can point to a passing mention in
the glossary or to a procedure call. The tables therefore prefer a
matching glossary heading or NetLogo definition. Searching for
`parasite-lay-egg` still recovers the call and the definition. The
[index checks](../tests/README.md#word-index) include the case where
local edits differ from what a reviewer will receive.

**Handoff.** The next model task is [V001](../tests/placement-trace.md)
in [issue #2](https://github.com/suorm/parasitism/issues/2). The question
about [agent-written review criteria](#2026-12-19--agency-and-the-persistence-of-gentes)
still needs its own literature record. The glossary supplies no new
behavioral observations that would justify naming a discovered
[episode](concepts/C010-emergent-ethogram.md).

## 2026-12-19 — Agency and the persistence of gentes

The researcher connected the original adversarial relationship to
[agency](concepts/C017-agency.md) and described [the *gentes*](concepts/C018-gentes.md)
through the analogy of a class and its instances. The notes for
[issue #7](https://github.com/suorm/parasitism/issues/7) preserve the
researcher's words alongside the agent's proposed comparisons.

**What the examples show.** In the [two-site choice](concepts/C017-agency.md#how-to-tell),
both matching and planning pick A with one material and B with the other.
With the material fixed, reversing the forecast would switch the planner's
choice alone. This works out [C005](concepts/C005-preference-representation.md)
on paper. [Prospecting](concepts/C014-prospecting.md) still needs traces
that distinguish observations from remote checks.
The [published comparisons](literature/review.md#agency-planning-and-evolution)
help distinguish the value of a capacity from its evolution. Whether
planning is necessary for the researcher's account of agency remains open.

In the [three histories](concepts/C018-gentes.md#how-to-tell), ancestry
and specialization can continue separately. [Work on cuckoo host races](literature/review.md#gentes-and-descent)
gives a reason to measure both. Does a capacity to specialize again count
as continuity? [H006](hypotheses.md#h006) concerns expressed specialization
and remains untested.

**Handoff.** The researcher merged [PR #6](https://github.com/suorm/parasitism/pull/6)
at `5e7c3b0` after correcting a quotation in [decision 0007](decisions/0007-human-review.md).
The review recorded no change to the proposed criteria. The separate
question of how agent-written criteria affect later reviews still needs
a literature record before drawing conclusions.

Next, design the requested word index. Try *gens* and *gentes*: can a
reader find both forms in context and distinguish the [historical use](archive/handoff.md)
from the open question? The first model task is still [V001](../tests/placement-trace.md).

## 2026-12-19 — Phase 2 merge and editorial handoff

The researcher merged [PR #4](https://github.com/suorm/parasitism/pull/4)
at `91796c1`, preserving the notebook and its independent review as two
commits. [Decision 0007](decisions/0007-human-review.md) records who opens
the next pull request and who judges it. The [contributor guide](../CONTRIBUTING.md)
and [review template](../.github/pull_request_template.md) are the first
application of that agreement, tracked in [issue #5](https://github.com/suorm/parasitism/issues/5).

The agent asked how proposing review criteria might influence the selection
of its own future work. Revisit this question after using the template:
which criteria did the researcher add, change or reject, and why?
The literature search on this analogy still needs a source and access record.

**Pending work.** The researcher asked about agency and *gentes* in the
context of [transgenerational survival](concepts/C001-transgenerational-survival.md).
Capture the original reasoning separately from proposed mechanisms.
For the requested repository-wide word index, agree on what counts as a
meaningful word before generating entries. The next model task remains
[V001](../tests/placement-trace.md).

## 2026-12-19 — Phase 2 cold-start review

**Pass (5/5).** A fresh GPT-6.3 Astra session read a clean checkout of
[`c0e171b`](https://github.com/suorm/parasitism/commit/c0e171b5e714a88c2ddd2c5d812057ee6ed4b8c1)
with no prior conversation. The only addition to the [cold-start prompt](continuity.md#cold-start-test)
asked the reader to omit extra context. All 19 citations resolved.
The researcher confirmed that the answers reflected the original intent.
No answer required correction or claimed an unobserved result.

1. **Objective.** The reader distinguished [lineage survival](decisions/0005-lineage-survival.md)
   from persistence of exploitation and transmission of nesting traditions.
2. **Model limits.** The [baseline](../model/ODD.md) assigns reproductive
   roles, so its verified trajectories cannot demonstrate their emergence.
3. **Next task.** The reader explained why [V001](../tests/placement-trace.md)
   must recover both same-tick replacements before egg handling changes,
   and how to check parentage, simulation history and the next random draw.
4. **Evidence.** The trace from [C006](concepts/C006-preference-induced-scarcity.md)
   through [RQ006](questions.md#rq006) and [H008](hypotheses.md#h008) ended
   at the unrun [E003](../experiments/protocols/competition.md). Its hand
   calculations do not establish a recruitment advantage.
5. **Deferred work.** Reopen [prospecting](concepts/C014-prospecting.md)
   when the Observatory can distinguish sightings, remembered sites,
   remote checks and placements.

This completes the [handoff check](https://github.com/suorm/parasitism/issues/1)
for [PR #4](https://github.com/suorm/parasitism/pull/4). Later discussions of
agency, *gentes* and human review remain to be recorded.

## 2026-12-18 — Phase 2: preserve and develop the research threads

Joined the local and GitHub histories at `b5f89ca`. The GitHub tip
`cae83d4` had the same tree as `legacy-netlogo-5.3`; the merge retained
the verified `6ff7737` tree and the three annotated tags.

The researcher clarified that a lineage returning to independent reproduction
can count as a success. [Decision 0005](decisions/0005-lineage-survival.md)
separates that outcome from persistence of exploitation and of architectural
traditions. The [concept register](concepts/README.md) reconstructs the
discussion from setup and natural sites through deliberation, competition,
observation and naming. It distinguishes the researcher's intent from
suggestions about the model. Raw dialogue is not required for handoff.

[Decision 0006](decisions/0006-research-continuity.md) places observation
before refactoring or changing egg identity. The [methods review](literature/review.md#environmental-inheritance-and-action)
and draft comparisons for [reconstruction](../experiments/protocols/environmental-reconstruction.md)
and [competition](../experiments/protocols/competition.md) extend the design.
No new rule or hypothesis trial was introduced. In particular, overlap in
preferred nests is a candidate explanation; no behavior here establishes
that a bird anticipates a rival.

**Verification:** On NetLogo 7.0.4, the [baseline checks](../tests/README.md)
again matched `scientific-baseline-v1` in all 876 smoke and 39 edge-case
rows. The targeted Java checks passed. The model tree is the one at
`b5f89ca`. These checks verify the reference used to design V001.

**Audit and handoff:** The alternative defaults are pilot suggestions.
The action repertoire, care requirement and ownership signal remain open.
The audit recovered three older questions that lacked reopening conditions:
[prospecting](concepts/C014-prospecting.md), [recombination](concepts/C015-inheritance.md)
and [signaling](concepts/C016-signaling.md). Like appraisal, temperament
and interface work, each now has a specific prerequisite in the register.
The [cold-start test](continuity.md#cold-start-test) needs an independent
reader. After Phase 2 review, begin [V001](../tests/placement-trace.md)
on the [Observatory branch](roadmap.md). Verify both placements and the
identity of the eventual hatchling's parent before estimating frequencies.

## 2026-12-14 — Repository becomes the research record

Confirmed that this is an independent research project. Moved the working
hypotheses, design rationale and prior-art findings into versioned records
that a new session can read without the original conversation. The
[historical handoff](archive/handoff.md) preserves the earlier project notes.

Phase 1 was merged by fast-forward to the tagged checkpoint. The compendium
branch moved the model and regression infrastructure and documented the
implemented rules in [ODD](../model/ODD.md). All ten seed/configuration
cases matched the tagged version; the targeted checks passed. Exact
scope and table fingerprints are in the [verification record](../results/README.md).

## 2026-12-14 — Prior art narrows the question

Identified precedents for evolving reproductive allocation, recognition and
egg appearance within one population (Takasu); developmental learning in
models of parasitism (Beltman et al.); and evolved perceptual specialization
(Holmgren et al.). Digital evolution already shows exploitation emerging
from one ancestor. Hickinbotham et al. found that recurrent independent
origins can sustain parasitism without durable parasite lineages. This made
ancestry essential to the proposed test.

The proposed mechanism is the causal alignment of inherited egg appearance
with learned targeting cues, under a shared behavioral architecture. The
[review](literature/review.md) records the findings and access limits, and
the [gap analysis](literature/research-gap.md) defines the claims they
support. A partly inaccessible chapter remains a limitation of the
comparison; it does not prevent tests of the mechanism.

## 2026-12-14 — Nest recognition and egg outcomes

Chose recognition of nest structure and environmental conditions over the
partially functional construction-routine explanation. Agreed on the
structural gate followed by close inspection, with evolved and fixed attention
treatments. Discussed how changing patches and reconstructed nest
conditions could preserve the value of familiarity after construction
skill is lost. See [decisions 0002 and 0003](decisions/README.md).

Identified a problem with the baseline's egg replacement: by the time an
adult host rejects a foreign egg, its original egg has already been
overwritten. The intended ecological change allows ordinary ejection to
preserve the original egg and allows occasional abandonment with the egg
still inside. A specific rate, care mechanism, and the fate of an accepted
clutch remain open. The [literature review](literature/review.md#egg-rejection-abandonment-and-eviction)
records evidence for ejection followed by desertion.

Agreed to pursue one bird population and labels computed from behavior.
Whether the agent has an ownership concept remains an experimental design
question. See [decision 0004](decisions/0004-emergent-roles.md).

## 2026-12-13 — Baseline migration and corrections

Preserved the original model, migrated to 7.0.4 with 66 widgets, and tagged
the corrected model after Phase 1. Seeded checks, targeted lifecycle and
measurement tests, a default-population run through tick 150, and a Phase 0
world import were completed at that checkpoint. The 5.3 runtime was
unavailable for a numerical cross-version comparison. See
[decision 0001](decisions/0001-scientific-baseline.md) and
[CHANGELOG.md](../CHANGELOG.md).
