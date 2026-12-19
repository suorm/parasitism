# C017: Where does agency reside?

**Origin:** 2026-12-19, the researcher on why the adversarial relationship
was interesting in the first place:

> It all started when I understood that the parasite and the host are in an adversarial relationship.
> I was fascinated by how abstract the generative part is in nature, because it's purely genetic from the side of the parasitic cuckoo's egg.
> I just want a valid perspective on what agency is and how it evolves.

Earlier in the same discussion, the researcher described acting now:

> I am thinking about the idea of agency, the ability to perceive the world and the self, deliberate on an action, plan by creating a tree of possible further actions and then finally act at that moment.
> That agency must reside somewhere.

## Mechanism

The agent's interpretation turns on two different trees. An observer can
draw a [tree of descent](C001-transgenerational-survival.md) after the fact.
Rejection could favor an inherited egg appearance over generations without
any bird anticipating rejection. The researcher's tree of possible actions
would have to influence a choice **before** its consequences were known.
It could include branches the bird never takes. The [class–instance analogy](C018-gentes.md)
asks what can persist when that particular decision maker is gone.

The egg remark records the motivation. In the [baseline](../../model/ODD.md#7-submodels),
the layer supplies the egg traits, the rearing site supplies a learned
template and the host can reject an egg. A [laying bird](../../model/parasite.nls)
checks its own timer and the current state of linked sites. These rules use
internal and external information. They implement neither an explicit
model of the self nor a search over future actions.

## How to tell

Consider a hypothetical choice using [C005's equal distances](C005-preference-representation.md).
Two familiar sites are equally near. Earlier inspections found `0111` at A
and `1110` at B. The target is `1111`, with bits numbered from the left.
There is time for one trip and at most one [repair](C004-environmental-reconstruction.md).
The bird last succeeded at A. Assume the sites have not changed.

| Proposed rule | Material restores only bit 1 | Material restores only bit 4 |
|---|---|---|
| Repeat the last success | A | A |
| Match the material to the remembered deficit | A | B |
| For each trip, compare the predicted mismatch after repair or inaction; choose the lowest | A | B |

Changing what the bird carries can reveal use of its own state. Even a
switch from A to B leaves two explanations. In a simulated planner we could
record the alternatives before departure, then replay the decision changing
only the predicted effect of repair from bit 1 to bit 4. Keep the material,
actual repair rule, memories, observations and random draws fixed.
If the forecast ranking reverses but the bird still chooses A, that counts
against the proposed search rule. A switch would show that the forecast
mattered in this implementation. [Other accounts of agency](../literature/review.md#agency-planning-and-evolution)
do not require explicit search.

**Evolution is a further question.** Comparing a supplied planner with
the matching rule on unfamiliar sites could test the value of planning.
To ask whether selection favors its use, the agent proposes varying how far
ahead a bird can search. Copy the search limit from the parent or, in a
control, from an adult sampled uniformly at laying, regardless of reproductive
success. Apply the same mutation rule. Test descendants under common
rearing conditions. Does deeper search change choices and yield more
mature offspring per opportunity after paying for search?
Does it spread more reliably under parental inheritance?
Even then, the algorithm was supplied.
Evolving the cognitive architecture is an agent suggestion, still open.

**Next:** Ask whether regulating action from self and world cues already
counts as agency for [RQ010](../questions.md#rq010), or whether the account
requires considering an action that is never taken.
