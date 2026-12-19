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
Rebuild the word index from those staged sources and include the resulting
pages in the same commit. Inspect the authored changes and the size of the
generated diff separately:

```powershell
python scripts/build-index.py
git add -- research/words/
git diff --cached -- . ':(exclude)research/words/**'
git diff --cached --stat -- research/words/
git diff --cached --check
python scripts/check-research.py
```

The builder reads the Git index. Edits made after `git add` will not
appear in the pages. If the checker reports a stale index or a broken
link, fix and stage the source before repeating the sequence. Review a
changed term in the rendered table and compare its occurrences with
`python scripts/build-index.py --find "term"`. GitHub marks the generated
pages so a reviewer can focus on the source changes first.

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

## Verify and open the pull request

Read `git log --reverse --oneline master..HEAD` as the proposed review
order. Inspect `git diff master...HEAD` for unrelated edits and run
`git diff --check master...HEAD`. Follow the [verification guide](tests/README.md)
for the NetLogo 7.0.4 regression and targeted Java checks.
Compare behavior-preserving baseline work with `-CompareBaseline` and
later variants with their own pre-change revision. For intentional changes,
explain the predicted and observed metric shifts.

On the topic branch, run `git push -u origin HEAD`.
Open a pull request against `master`, link the issue and assign its milestone.
Use a closing reference such as `Closes #5` only when merging would
complete the issue.
Replace the [template prompts](.github/pull_request_template.md) with
your answers. Prefer links to specific revisions so the reviewer can
revisit the evidence after further edits.

## Review and revise

The open pull request is the handoff. The researcher can review it on
GitHub without running the contributor's tools:

1. Start with the issue. What observation would show the change falls
   short? For a proposed review rule, try it on a past contribution.
   Could the 40-file commit in [PR #4](https://github.com/suorm/parasitism/pull/4)
   satisfy the rule and still leave the scientific decisions hard to find?
2. In **Commits**, read each rationale and its diff. Check quotations,
   alternatives and claims against their sources. Follow one claim back
   to its last actual evidence.
3. In **Files changed**, review the combined effect and use **Viewed**
   to track progress. Check that the final comparison answers the issue
   and that conclusions stay within the evidence.

The researcher can leave line comments, suggest wording or edit the
branch directly. If the agent opened the PR through the researcher's
account, GitHub treats the researcher as the author. Use comments to
record the review; GitHub does not allow formal self-approval.

Before revising, fetch the branch and incorporate any edits by the
researcher. Rerun affected checks and push follow-up commits to the
same branch. Preserve published commits so comments keep their context.
Reply with the revision and evidence, update the PR and return it for review.

## Merge or close

Only the researcher takes the final action on GitHub:

- **Accept.** First preserve consequential reasoning from review in the
  [research record](research/README.md). Use **Create a merge commit** by
  default to keep the reviewed commits and the point of acceptance.
  Reserve annotated tags for [scientific checkpoints](research/decisions/0001-scientific-baseline.md).
  Pin each run to the exact revision used.
- **Decline.** Close the PR with a reason. Keep unfinished work on the
  issue with its next step or reopening condition. If the decision matters
  scientifically, carry the rationale into a separate reviewed note so it
  survives outside the closed branch.

After a merge, update `master` as above and confirm the branch appears
in `git branch --merged master`. The researcher can then delete the merged
branch on GitHub and locally, for example with `git branch -d docs/clarify-recruitment`.
Keep unmerged work until the researcher decides what to do with it.
