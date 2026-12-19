# Contributing to The Emergent Adversary

The contributor prepares and checks a change, publishes the branch and
opens a pull request. The researcher reviews it, asks for revisions as
needed and decides whether to merge it. This [division of responsibilities](research/decisions/0007-human-review.md)
applies whether a person or an agent prepares the work.

## Edit for scientific meaning

Before calling an edit a wording correction, ask: **would the same
observation still count for or against the claim?**

For example, [H008](research/hypotheses.md#h008) predicts a recruitment
advantage per opportunity. Correcting a misspelling of *recruitment* is
editorial. Changing *per opportunity* to *per egg laid* changes the test.
Suppose a bird has two opportunities, can lay only once and produces one
mature recruit. The two measures give 0.5 and 1 respectively.
Keep the correction in a `docs:` commit. Propose the new measure separately,
explain which opportunities it excludes and review the consequences for
[E003](experiments/protocols/competition.md).

- Put each idea in [the record that owns it](research/continuity.md#trace-a-claim-in-both-directions).
  Keep stable IDs and link to the original with a relative path.
  When an idea changes, preserve the earlier reasoning and link its successor.
- Attribute the researcher's intent, contributor suggestions, published
  findings and observations from runs. Quote only recoverable words.
  Keep raw conversations private. Record sources and access limits in the
  [literature record](research/literature/search-log.md).
- Use the [evidence rules](research/continuity.md#status-and-evidence).
  Label examples and predictions. A successful software check can verify
  a measurement procedure while the scientific hypothesis remains untested.
- Use descriptive Markdown headings. Break lines at sentence or clause
  boundaries and leave unrelated paragraphs in place. Read both the
  rendered page and the diff to catch changes in emphasis or meaning.
