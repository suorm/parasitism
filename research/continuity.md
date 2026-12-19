# How to carry a research thread across sessions

The unit of memory is a question we can return to. Keep its origin, including
the researcher's own words where they change the meaning, and the reasoning
needed to challenge it. We borrow fixed identifiers, cross-references and
a [register](concepts/README.md) from [Luhmann's account of his Zettelkasten](https://luhmann.surge.sh/communicating-with-slip-boxes).
The work states and evidence checks below are specific to this project.

## Session protocol

1. **Resume.** Read [the index](README.md), the newest relevant
   [log entry](research-log.md) and [roadmap](roadmap.md). Check the branch,
   revision and local edits. Follow the active concepts to decisions, contrary
   evidence and unmet prerequisites. Say what is established and what comes
   next before changing the design.
2. **Capture at a change of topic.** Update a concept or give a new one the
   next unused ID. Preserve an alternative even when we choose against it.
   Attribute statements to the researcher, an agent, a source or a run. Mark
   a retrospective reconstruction as such. Quote only recoverable wording;
   preserve a correction alongside the reading it displaced. If writing is
   unavailable, give the researcher a short pending checkpoint to carry forward.
3. **Develop.** Ask what else would produce the observation, what to hold
   fixed and what would distinguish the explanations. Locate primary sources
   and record access limits. A decision needs a rationale; a hypothesis needs
   a possible adverse result. A promising discussion alone supplies neither
   experimental evidence nor approval of every suggested parameter.
4. **Reconcile before handoff.** Compare topics, corrections and unresolved
   forks against the register. For each, point to a record, a reason for
   closing it or an explicit gap. Update the roadmap if priorities changed.
   After a milestone, add a dated log entry: change and evidence, unresolved
   choices, next action, and anything still pending. Link the commit or PR
   when available; the introducing revision identifies a record until then.

Keep any raw conversation archives private, outside this public repository.
The curated record must work without them. Never depend on a session ID, a
machine-local path or a temporary export to explain a scientific decision.

## Adding a concept

Use `research/concepts/CNNN-short-name.md`, a single row in the
[register](concepts/README.md) and a return link from the corresponding
[question](questions.md). The register owns the status. Use this outline:

```markdown
# CNNN: Short name

**Origin:** YYYY-MM-DD, source and context. Identify who proposed what.

What did the idea mean? Give a concrete example or a short attributed quote.

## Mechanism

Define the quantities or relationships. Identify what the baseline supports.

## How to tell

Give a rival explanation, a distinguishing observation or control, and
the remaining uncertainty. Link related concepts and literature or note
what evidence is missing.

**Next:** One action that would reduce uncertainty.
```

Use `**Revisit when:**` instead of `**Next:**` for deferred work, and
`**Evidence:**` with a result link for evaluated work. Rejected and superseded
records retain `**Reason:**` and a link to the evidence or successor. Keep
IDs stable through renaming. When splitting an idea, link both descendants
from the original and retain the history of the split.

## Status and evidence

| Status | Evidence needed to use it |
|---|---|
| Captured | An attributed idea and a next investigation. |
| Exploring | A concrete alternative or unresolved design fork. |
| Grounded | Relevant literature checked, including limits and competing explanations. |
| Formalized | A mechanism or measurement defined precisely enough to reproduce on an example. |
| Testable | An executable comparison with controls, outcomes and a criterion for failure. |
| Implemented | A link to the implementation revision and verification. |
| Evaluated | A linked run and analysis, including null or contrary outcomes. |
| Deferred | A named event or prerequisite that will reopen the question. |
| Superseded | A reason and a link to the replacement. |
| Rejected | A reason and the evidence or decision behind it. |

These are work states. An accepted direction may still be exploratory, and
an evaluated hypothesis may have failed. Reopen earlier stages when an
assumption breaks; record why in the log.

## Trace a claim in both directions

| Record | What it owns |
|---|---|
| Concept `C` and question `RQ` | Origin, alternatives, next step and observable question. |
| [Decision](decisions/README.md) | Choice, rationale, consequences and any supersession. |
| [Hypothesis `H`](hypotheses.md) and [protocol `E`](../experiments/README.md) | Prediction, comparison and pre-run commitments. Use `V` for software verification. |
| Implementation and run | Model commit, environment, seeds, settings, outputs and analysis. Name the protocol and its revision. |
| [Result](../results/README.md) and [manuscript](../manuscript/README.md) | What happened, with uncertainty, and exactly which claim it supports or weakens. |

Link forward when an artifact is created and back to the question it serves.
Use ID-only headings for questions and hypotheses (`## RQ001`, `## H001`).
Give each protocol a title like `# E001: Title` and index it with its
hypothesis links in [experiments](../experiments/README.md).

For example, [competition](concepts/C006-preference-induced-scarcity.md) →
[RQ006](questions.md#rq006) → [H008](hypotheses.md#h008) →
[E003](../experiments/protocols/competition.md) currently ends at a **draft**.
[V001](../tests/placement-trace.md) would test the instrument this requires.
Passing V001 could not establish H008.

## From an idea to a reviewed change

When a next step in the register becomes actionable, follow the
[contributor guide](../CONTRIBUTING.md#start-with-one-decision) from issue
to review. Under [decision 0007](decisions/0007-human-review.md) the
contributor opens the pull request and the researcher decides its outcome.

Before closing an issue, ask what a reader of a fresh clone would miss.
Move consequential reasoning from review into [the appropriate record](#trace-a-claim-in-both-directions).
Link a changed decision to its predecessor and give deferred work a
reopening condition. If the branch is declined, preserve any scientific
lesson through a [separate reviewed change](../CONTRIBUTING.md#merge-or-close).
Pin [runs](../experiments/README.md#record-a-run) to exact model revisions
and identify scientific checkpoints with annotated Git tags.

## Milestone audit

Run `python scripts/check-research.py` from the root after
[staging the records and word index](../CONTRIBUTING.md#make-each-commit-reviewable).
Resolve structural failures, then review what automation cannot:

- Which open thread has gone untouched, or has met its revisit condition?
  Develop, explicitly defer or close it with a reason.
- Which interpretation became more certain without new evidence? Which
  contradictory observation, null run or discarded alternative is missing?
- For each changed mechanism, can one reach its purpose and comparison?
  For each claim, can one recover the inputs, analysis and strongest rival?
- What was only discussed, and what was decided, implemented or actually
  measured? Correct the record where a reader could confuse them.

### Cold-start test

At a phase boundary, give a fresh reader or session **only a clean checkout
of the revision under review** and this prompt:

> Starting at AGENTS.md, explain the researcher's objective, what the
> executable model can demonstrate, why the next task comes first and how
> to verify it. Trace one hypothesis to its last actual evidence. Identify
> a deferred idea and its reopening condition. Cite paths for every answer.

The researcher checks the answers against the originating discussion and
the cited files. A pass requires all five answers, no invented result and
no oral correction. Log the tested revision, reader, missing information and
outcome. Repair gaps at their source and repeat with a fresh reader. Link
checks or a review by the author of the notes cannot certify this test.
