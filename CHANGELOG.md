# Changelog

Scientific checkpoints are identified by annotated Git tags. See the
[research log](research/research-log.md) for the reasoning and the
[verification guide](tests/README.md) for how to check the model.

## [Unreleased]

### Added

- Versioned research record: questions, hypotheses, literature and search log,
  decisions, proposed experiment protocol, and baseline ODD description.
- Agent instructions, software citation metadata, a Windows regression runner,
  and the previously temporary targeted verification checks.
- [Linked research notebook](research/concepts/README.md), continuity audit
  and handoff procedure. Added draft comparisons for reconstruction and
  competition and a verification design for the Behavioral Observatory.
- [Contributor guide](CONTRIBUTING.md) and [pull request template](.github/pull_request_template.md)
  for human review of research and software changes.
- Research notes on [agency](research/concepts/C017-agency.md) and
  [what persists across generations of specialists](research/concepts/C018-gentes.md).
- [Word index](research/index.md) with source counts and passage lookup,
  and a [glossary](research/glossary.md) of project terms.

### Changed

- Moved the NetLogo model and its includes to `model/`, and the BehaviorSpace
  regression configuration to `tests/`. Updated the model's Info tab.
- Put the Behavioral Observatory ahead of refactoring and ecological changes
  in the [research roadmap](research/roadmap.md).

## `scientific-baseline-v1` (`0b1f954`)

- Corrected learned nest timing, mutation and trait bounds, orphan handling,
  and the selection of viable eggs for care and parasitism.
- Guarded diversity calculations for populations with fewer than two members,
  validated setup inputs, and aligned plots and terminal measurements with
  simulation ticks.

## `baseline-netlogo-7.0.4` (`aa4c297`)

- Migrated the model to native NetLogo 7.0.4 format and added a seeded headless
  smoke test.

## `legacy-netlogo-5.3` (`420920c`)

- Preserved the original NetLogo model and source files.
