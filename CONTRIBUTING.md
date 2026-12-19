# Contributing to The Emergent Adversary

The contributor prepares and checks a change, publishes the branch and
opens a pull request. The researcher reviews it, asks for revisions as
needed and decides whether to merge it. This [division of responsibilities](research/decisions/0007-human-review.md)
applies whether a person or an agent prepares the work.

## Start with one decision

Open a [GitHub issue](https://github.com/suorm/parasitism/issues) when
there is an action to take. State the question, relevant research IDs,
prerequisites, proposed change and how a reviewer can tell it is complete.
Assign the [milestone](https://github.com/suorm/parasitism/milestones)
for its [roadmap phase](research/roadmap.md).
Ideas waiting on evidence belong in the [concept register](research/concepts/README.md)
with a next step or a reason to revisit them.

A phase may need several pull requests. If two changes could land
independently, give each its own branch and review, one at a time.
For instance, recording egg replacements and changing the replacement
rule need different tests and separate reviews.

After the previous review concludes, check `git status --short --branch`.
Start with a clean working tree and account for any local commits.
From the repository root, update `master` and create a short, descriptive
`purpose/topic` branch. For example:

```powershell
git fetch origin
git switch master
git merge --ff-only origin/master
git switch -c docs/clarify-recruitment
```

If `master` has diverged, inspect the history with the researcher before
continuing. Base the next contribution on the accepted work.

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

## Make each commit reviewable

Give each commit one purpose a reader can describe in a sentence.
Keep a concept, its register entry and its return links together.
Likewise, pair a model change with the checks that demonstrate its effect.
Separate mechanical refactoring from changes to behavior.

Stage the relevant hunks with `git add -p` and add new files by name.
Inspect the proposed commit, then check the staged research record:

```powershell
git diff --cached
git diff --cached --check
python scripts/check-research.py
```

The checker reads the Git index. A link to a file that exists only in
your working tree will fail. Fix the source, stage it and check again.

Run `git commit`. Write a short imperative subject and choose a prefix
that tells the reviewer what to look for.
Use `docs:` for editorial work, `research:`, `decision:`
or `literature:` for changes to the argument, and `experiment:` or `results:`
for protocols or outcomes. For code, choose `feat:`, `fix:`, `refactor:`,
`test:` or `tooling:` as appropriate.

Explain why the change matters in the body and reference the issue and
relevant research IDs. For example:

```text
docs: distinguish editorial corrections from scientific changes

A small wording change can alter which reproductive opportunities
count. Use a worked example from H008 to help an editor spot that
difference and trace the affected protocol.

Refs: #5, H008, E003
```
