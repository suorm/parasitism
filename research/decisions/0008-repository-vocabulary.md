# 0008: Index the vocabulary of the whole repository

**Status:** Agreed scope · **Recorded:** 2026-12-19

## Context

The researcher asked:

> Let's index every meaningful word occuring throughout.

A reader might remember *afterlife* without knowing the concept ID, or
find `parasite-lay-egg` in a proposed test and want to see the rule it
exercises. A list of accepted terms would miss ideas still being named.

## Decision and rationale

The researcher chose repository vocabulary: include the research prose,
bibliography, model, tests and tools. Keep words that occur only once.
Publish the short list of grammatical exclusions and explain which
formatting is ignored. Indexing prose alone would lose the route into
the implementation. Including every grammatical word would make the
index harder to browse.

Give the reader two ways in. A generated word index reports uses and
points back to context. A separately edited glossary explains selected
meanings, including phrases and alternative forms. Label the archive:
the [historical handoff](../archive/handoff.md) and the
[current roadmap](../roadmap.md) use different phase numbers.

## Consequences

Keep different spellings recoverable. For example, a search for *gens*
and one for *gentes* should each have an auditable count. The glossary
can explain their relationship without deciding [what persists](../concepts/C018-gentes.md).
As with [naming a behavior](../concepts/C010-emergent-ethogram.md), a
name or its frequency supplies no evidence for a mechanism.

The [word index](../index.md#counting-rules) describes the agent's counting
and navigation proposal for [issue #9](https://github.com/suorm/parasitism/issues/9).
