# C005: Preference representation and deliberation

**Origin:** 2026-12-18, researcher: “Measurement determines the choice of
action.” The researcher also raised preference representation and social
choice. The following formalization is a proposal.

## Mechanism

At a decision, separate **observations** (what was attended), **preferences**
(which conditions matter), **beliefs** about action effects, and **capabilities**
(feasible actions). Reproductive success is measured by the observer.

For stable cues, represent both observation `x` and ideal `p` as 0/1
vectors. A candidate distance is `D(x,p) = sum_i a_i v_i |x_i - p_i|`.
The inherited mask `a` selects inputs. Optional nonnegative importance
weights `v` differ from the signed
[developmental prototype](../decisions/0002-developmental-imprinting.md).
Full attention and unit weights recover Hamming distance. Use a threshold
for an acceptable site; estimate the effect of actions separately.

Under Hamming distance, `0111` and `1110` are equally far from `1111` but
need different repairs. The residual identifies the deficit. A proposed cycle is to sense,
compare, choose a feasible action, act and sense again. The change in
distance is feedback; patch drift could also have caused it.
[C017](C017-agency.md) asks whether a bird must consider the repair
before it decides which site to visit.

## How to tell

Contrast an inherited response with trial and error under equal action and
observation budgets. Compare both against a policy using distance alone.
For shared sites, full attention, equal weights and free binary choices give an
observer benchmark: bitwise majority minimizes total mismatch. Ideals
`110`, `101`, `011` yield `111`. Compare realized conditions with that
benchmark and a last-actor control before inferring collective choice.
No voting rule is assumed. The [attention treatment](../decisions/0003-evolved-attention.md)
precedes experiments on the importance weights.

**Next:** Specify which actions are available before and after inspection.
In the [two-site example](C017-agency.md#how-to-tell), what can the bird
still do if the remembered deficit has changed by the time it arrives?
Keep fitness and familiarity as separate outcomes in
[reconstruction](C004-environmental-reconstruction.md).
