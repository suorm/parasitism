# C010: Discovering and naming behavioral patterns

**Origin:** 2026-12-18, researcher on how to name a newly noticed pattern
when no dictionary word fits. The agent proposed a versioned ethogram:
a catalog of behaviors defined by observations.

## Mechanism

Start with a grammar of actors, events, objects, relationships, time and
outcomes. Use sequential pattern mining to find recurring action orders in
[traces](C009-behavioral-observatory.md) and temporal motifs to find repeated
interactions among actors. Replace identities by variables while preserving
equality: `A → B → A` differs from `A → B → C`. An anomaly, cluster or change
point is a lead to inspect. A validated pattern can itself be a component
of a longer one.

For example, `M0001 v1` could name the [same-tick replacement pair](../../tests/placement-trace.md).
This is a hand-specified example, not a discovery. Each entry should include:

- Stable ID, versioned matching rule, time window, examples, counterexamples
  and pointers to the underlying traces.
- Literal description, preferred term, synonyms and related or broader
  patterns. Renaming does not change the detector. Changing the criterion
  requires a new version.
- Candidate explanations, alternative mechanisms, exposure denominator,
  discovery runs, independent checks and review status.

Prefer established terms when they fit. A language model may suggest a
caption, look for prior usage or propose a coinage. Attribute the suggestion
and retain the literal description for review. The name supplies no evidence
for a mechanism. For instance, an *incubation treadmill* would require
repeated resets with prolonged failure to hatch; two replacements alone do
not qualify.

## How to tell

Compare recurrence with a null that respects timing, site access and numbers
of actions. Freeze definitions before checking on new seeds. Record how many
patterns were searched and account for multiple comparisons. Keep outliers
for inspection even if too rare to validate. No label enters the bird's
policy. See [methods and limits](../literature/review.md#detecting-and-naming-episodes).

**Next:** Specify examples where identity reuse, different nests or changed
event order must split otherwise similar sequences. Test those distinctions
before clustering. Leave unmatched patterns unnamed.
