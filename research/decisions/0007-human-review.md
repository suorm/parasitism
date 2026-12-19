# 0007: The contributor opens the pull request; the researcher decides

**Status:** Agreed division of responsibilities · **Recorded:** 2026-12-19

## Context

The first commit of [PR #4](https://github.com/suorm/parasitism/pull/4)
(`c0e171b`) changed 40 files. A reader could follow the links in the
finished notebook but could not review the research decisions separately
from the new protocols and tooling in the commit history.

The agent initially proposed handing over a published branch for the
researcher to turn into a pull request. The researcher corrected that
proposal:

> You would also be creating the pull request. I would review and decide to either merge or not.

## Decision and rationale

The contributor prepares the commits, verifies the work, publishes the
branch and opens the pull request with evidence and a suggested reading
order. This makes explaining the change part of producing it.
The researcher reviews the argument and can request revisions.
Only the researcher merges the pull request or closes it without merging.

## Consequences

The researcher described the moment of handoff:

> So at that moment, you are the generator and I am the discriminator.

These roles describe a moment in review. The researcher can also originate
an idea or edit a draft. When the agent proposes review criteria for its
own future work, the researcher decides whether those criteria are useful.

Under [decision 0006](0006-research-continuity.md), the reasoning behind a
consequential review belongs in the research record. Accepting a hypothesis
into that record leaves the question of its truth open.
