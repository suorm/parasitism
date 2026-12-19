# Project instructions

The Emergent Adversary is independent research on how exploitation and
specialization evolve in a shared population of autonomous agents. NetLogo
7.0.4 is the experimental platform. The research record is in the repository.

## Start here

- Read [the research index](research/README.md) and the latest relevant
  [research log](research/research-log.md) entry when resuming research.
- Read [the ODD model description](model/ODD.md) before changing simulation
  rules, and [the verification guide](tests/README.md) before running tests.
- Check the current branch and edits. Use [the roadmap](research/roadmap.md)
  and [concept register](research/concepts/README.md) for active work and
  open decisions. Archived documents are historical sources.

## Contributing

- Follow [the contributor guide](CONTRIBUTING.md). Work on one topic branch
  at a time from current `master`, linked to a GitHub issue and milestone.
  Separate editorial fixes from changes to scientific meaning.
- Prepare reviewable commits, verify them, push the branch and open the
  pull request using [the template](.github/pull_request_template.md).
  Identify agent assistance and give the researcher the PR link.
- Address feedback in additional commits, preserving the researcher's edits.
  Only the researcher may merge or close the PR. Leave auto-merge off.

## Research continuity

- Follow the [session protocol](research/continuity.md). Before a topic
  change, capture significant new ideas, attribution, alternatives and open
  questions. Separate the researcher's intent from agent suggestions.
- At handoff reconcile the discussion with the register. Give each open
  concept a next step or a trigger for revisiting it. Flag pending captures
  explicitly if unable to write. Keep raw conversation exports private.
- After staging source changes, [rebuild and stage the word index](CONTRIBUTING.md#make-each-commit-reviewable)
  and run `python scripts/check-research.py`.
  At milestones perform the [audit](research/continuity.md#milestone-audit)
  and arrange a cold-start check at phase boundaries.

## Implementation and verification

- Preserve the annotated tags `legacy-netlogo-5.3`,
  `baseline-netlogo-7.0.4` and `scientific-baseline-v1`.
- Open `model/demo.nlogox` in NetLogo 7.0.4. Keep its `.nls` includes beside
  it. Preserve the scheduler, random draws, supported inputs and older world
  behavior during mechanical refactors.
- From the repository root in PowerShell, run `.\scripts\run-regression.ps1`
  and the targeted Java check documented in [tests/README.md](tests/README.md).
  For behavior-preserving work on the scientific baseline, add
  `-CompareBaseline`. Compare later model variants with their own pre-change
  reference. For explicit behavior changes, explain expected and observed
  metric shifts.
- Keep simulation mechanics and observer measurements separate. Any eventual
  reproductive-role label is computed from behavior and has no path into an
  agent's policy, inherited state, or random draws.

## Research records

- Use ordinary Markdown with descriptive headings and relative links. Link to
  a canonical source rather than copying the same record into several files.
- Cite primary sources by DOI or stable URL; keep publication metadata in
  [references.bib](research/literature/references.bib). Record search queries,
  dates and access level in the [literature record](research/literature/search-log.md).
  Distinguish published results, project observations and interpretations.
- Before a hypothesis run, record the hypothesis ID, intervention, control,
  outcome and criterion that would count against it. Afterward, link the run to
  its model revision, NetLogo version, parameter grid, seeds, outputs and
  analysis. Record null results, extinctions and deviations from protocol.
- Record consequential decisions and their rationale in
  [research/decisions/README.md](research/decisions/README.md). Mark proposals
  as proposals. Update the [research log](research/research-log.md) after a
  substantive milestone so the next session can resume from evidence and open
  questions.
- Discuss design choices in terms of competing explanations and observable
  outcomes. Keep biological inspiration at the level of agents and their
  environment.
