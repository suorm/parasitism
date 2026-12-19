# Prior art: the evolution of brood-parasitic specialization

**Scope:** Exploratory review begun on 2026-12-14 and extended on
2026-12-18 and 2026-12-19. See the [search log](search-log.md) and
[BibTeX bibliography](references.bib).

**Finding:** Single-population brood-parasitism models, learned host choice,
evolving recognition and spontaneous digital parasitism all have strong
precedents. The narrower [open question](research-gap.md) is whether
structure-first developmental recognition and inherited egg appearance can
jointly maintain specialized exploitation among agents sharing one policy
architecture, with no assigned adversarial identity.

## Closest computational precedents

The source column describes the material used here. An abstract or indexed
excerpt supports only the stated comparison.

| Study | What was represented or tested | Source used |
| --- | --- | --- |
| [Yamauchi (1993, 1995)](https://doi.org/10.1006/anbe.1993.1195) | Quantitative genetic models examined parasitism, recognition and clutch size. The [1995 model](https://doi.org/10.1086/285748) also included allocation between intra- and interspecific laying. Parasitic allocation is an explicit trait in this line of work. | 1993 described in the [Lyon and Eadie review](https://doi.org/10.1146/annurev.ecolsys.39.110707.173354); 1995 publisher abstract |
| [Cichoń (1996)](https://doi.org/10.1093/beheco/7.2.137) | Simulated specified parental and parasitic strategies on homogeneous breeding sites. Compared a facultative route with obligate parasitism and examined conditions for coexistence and invasion. | Abstract and indexed model excerpt |
| [Beltman, Haccou and ten Cate (2003)](https://doi.org/10.1093/beheco/arg082) | Combined foster-song learning with a recurrence model and a gradual individual-based model. The latter relaxes binary roles through a heritable laying tendency `p`. Flexible song learning can make mates scarce for rare parasites. This is a close precedent for development affecting the origin of a tactic. Its learning concerns song and mate choice; external foster hosts do not coevolve as one population with the birds under study. | Indexed methods and discussion excerpts |
| [Takasu (2004)](https://doi.org/10.1007/s10144-004-0192-x) | Individual-based model of an inherited ratio of eggs allocated to conspecific nests, with asexual and sexual transmission variants. The ratio is specified even though its distribution can evolve. | Publisher abstract |
| [Takasu (2017)](https://doi.org/10.1007/978-3-319-73138-4_7) | Individual-based model varying parasitic allocation, rejection ability and egg appearance within one species. With small egg variation, the model can converge on similar eggs and approximately neutral selection on recognition. With larger variation, rejection can strengthen and parasitic allocation can decline. | Publisher abstract and indexed text specifying the three quantitative traits; full methods unavailable. The book cites 2017; the chapter first appeared online in 2018. |
| [Baran and Reeve (2015)](https://doi.org/10.1086/683227) | Game-theoretic model of joint investment in parental care, parasitism and resistance; an individual can use both reproductive tactics and be parasitized. The allocation categories are given. | Abstract |
| [Pöysä and Pesonen (2007)](https://doi.org/10.1086/509943) | Simulated how targeting safer nests can favor invasion of rare parasitic tactics. It distinguishes choosing good sites from merely scattering eggs across sites. | Abstract |
| [Krüger and Kolss (2013)](https://doi.org/10.1111/jeb.12238) | Tested whether already identified cuckoo host races would differentiate or be swamped by gene flow. [Moglia (2022)](https://doi.org/10.17615/pkg4-ff74) examined drift and nest-choice errors under assumed host preferences and found that neutral or stochastic processes can generate apparent host-race patterns. | Abstract; public thesis abstract and methods/results excerpts |
| [Wang et al. (2025)](https://doi.org/10.1002/ece3.71721) | Individual-based stochastic inheritance and reinforcement under habitat fragmentation. Cuckoos and hosts start as separate populations, and female cuckoos are assigned an inheritable host preference. Learning adjusts behavior probabilities within lifetimes. | Open full text, sections 2.1–2.4 |
| [Lyu et al. (2025)](https://doi.org/10.1126/sciadv.adx8063) | Theory and comparative evidence support a route in which increasing care costs under environmental stress favor parasitism; persistence can require additional life-history changes. The model evaluates explicit reproductive allocations. | Open full text, model results |

[Takasu's 2005 conference abstract](https://doi.org/10.14848/esj.ESJ52.0.255.0)
already describes an individual-based study of conspecific parasitism,
recognition and female-specific egg markings. It independently establishes
the early precedent; it does not supply the later chapter's full selection
and scheduling rules. [Jaatinen, Lehtonen and Kokko (2011)](https://doi.org/10.1093/beheco/arq162)
are a related starting point for the dependence of tactic choice on
individual state.

## Gentes and descent

In common cuckoos a *gens* (plural *gentes*) is a host-specific race.
[Gibbs et al. (2000)](https://doi.org/10.1038/35025058) found an association
between maternal ancestry and host use. They also inferred past host
switches and suggested that a given British gens could have arisen more
than once. In the British sample they knew which host raised each chick,
but did not know the appearance of the egg it came from
([author copy](https://u.osu.edu/gibbslab/files/2015/09/35025058-14uu57d.pdf), pp. 183–185).

[Fossøy et al. (2016)](https://doi.org/10.1038/ncomms10272) examined
eggs directly. In their sample, cuckoos laying unmarked blue eggs shared
an ancient maternal lineage despite using several host species. Grouping
birds by host, egg appearance or ancestry can give different answers.
For [RQ004](../questions.md#rq004) this matters even in a simulation:
defining a lineage by the recipient it uses would hide switches and
make specialization partly true by definition.

## Learned targeting and inherited appearance

The coupling of inherited egg phenotype with foster experience is older
than the original NetLogo model. [Dillenseger's review](https://doi.org/10.1111/jav.03252)
traces versions to Gurney and Punnett. [Takasu et al. (1993)](https://doi.org/10.1086/285574)
explicitly assumed maternal egg inheritance and chick imprinting, treating
each host-associated lineage independently for host use and egg phenotype
([public author copy](https://lab.rockefeller.edu/cohenje/assets/file/213TakasuKawasakiCuckooHostDefensesAmNat1993.pdf)).
[Merondun et al. (2025)](https://doi.org/10.1126/science.adt9355) found evidence
for inherited differences in cuckoo eggs, with different inheritance patterns
for background color and markings. A single copied appearance vector in the
simulation is an abstraction.

- **Developmental experience:** [Payne et al. (2000)](https://doi.org/10.1006/anbe.1999.1283)
  experimentally changed the adults' preferred host by changing their foster
  species. This shows a role for early experience in indigobirds; the study
  points to the foster parents and does not isolate nest structure.
  [Teuschl, Taborsky and Taborsky (1998)](https://doi.org/10.1006/anbe.1998.0931)
  found a familiarity effect in one of two test years in a small set of
  hand-reared cuckoos and proposed a sequence of search mechanisms.
  [Koleček et al. (2020)](https://doi.org/10.1007/s00114-020-1667-0) found
  evidence consistent with habitat imprinting at the scales examined.
  [Yang, Liang and Møller (2018)](https://doi.org/10.1007/s00265-018-2542-2)
  found evidence consistent with host imprinting when two potential hosts
  built similar nests. These observations motivate competing cue hypotheses.
- **Artifacts and access:** [Moksnes and Røskaft (1995)](https://doi.org/10.1111/j.1469-7998.1995.tb02736.x)
  found that 77% of cuckoo eggs in their museum sample occurred in nests of
  hosts with sites resembling those of the corresponding egg morph's
  principal host. [Soler et al. (2014)](https://doi.org/10.1007/s00442-014-2901-2)
  manipulated nest size and clutch color, and [Wang et al. (2022)](https://doi.org/10.1007/s10071-021-01574-5)
  manipulated nest size: features of the nest can influence laying choices.
  [Hauber et al. (2024)](https://doi.org/10.1098/rspb.2023.1734) linked nest
  accessibility with host use in a comparative dataset of about 6,200
  species. These studies motivate perceivable nest cues. Whether a bird learns
  those cues from its own natal nest, or later builds using them, is a
  separate claim; see [Healy (2022)](https://doi.org/10.1016/j.cub.2022.06.078).
- **Targeting and filtering:** [Liang, Yang and Takasu (2016)](https://doi.org/10.1007/s10164-015-0455-3)
  show theoretically that opportunistic and matching-based laying can both
  be optimal. [Zhang et al. (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9943643/)
  found a preference for a matching egg-color morph in a redstart system;
  [Xiao et al. (2026)](https://doi.org/10.1007/s10682-026-10385-4) report no
  comparable preference in Oriental reed warblers. [Liénard et al. (2025)](https://doi.org/10.1007/s00265-025-03664-7)
  note that ejection may explain why surviving parasitic starling eggs are
  more similar to host eggs. Our experiments should record attempted
  placement and rejection as separate events.
- **Prospecting and learning models:** [Honza et al. (2002)](https://doi.org/10.1006/anbe.2002.1969)
  documented nest observations and visits with and without laying.
  These behaviors support modeling prospecting without establishing
  planning or when search begins relative to mating. [Bateson and Horn (1994)](https://doi.org/10.1006/anbe.1994.1289)
  and [McCabe (2019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6558373/)
  inform the choice of a small developmental recognition model.
  [Beltman and Haccou (2005)](https://doi.org/10.1016/j.tpb.2005.01.001)
  showed that learned habitat preferences and selection can contribute to
  lineage divergence in a different setting.

The experimental evidence above supports investigating the cue channels
separately. Except where an open full text or author copy is linked,
these summaries rely on the abstracts or indexed extracts.

## AI and artificial life precedents

- [Ray's Tierra (1991)](https://tomray.me/pubs/alife2/Ray1991AnApproachToTheSynthesisOfLife.pdf)
  produced digital parasites from one reproductive ancestor. The programs
  did not begin with host and parasite roles. This is a direct precedent for
  the broad emergence claim.
- [Holmgren, Norrström and Getz (2007)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2323561/)
  examined evolving perceptrons for exploiter host recognition; generalists
  evolved into specialists. With coevolving cues, they reported transitions
  between specialization and generalization. The ecological groups were
  given, and the recognition weights varied heritably. The present design
  instead asks what evolves when a heritable sensory budget operates on
  templates acquired anew by each juvenile.
- [Hickinbotham, Stepney and Hogeweg (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8334846/)
  observed recurrent origins of parasites from ordinary digital replicators,
  even after complex defenses evolved. Population counts alone cannot
  distinguish this outcome from durable exploiter lineages.
- [Arbilly et al. (2010)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3093245/)
  found coevolution of social-foraging tactics and learning resolution in
  an agent-based producer–scrounger model. [Kozielska and Weissing (2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10857588/)
  modeled evolution and learning jointly in simple neural controllers
  under environmental variation. These are useful computation-level
  comparisons for evolved perceptual attention and learning.

## Agency, planning and evolution

**What counts as an agent?** [Barandiaran, Di Paolo and Rohde (2009)](https://doi.org/10.1177/1059712309343819)
propose that an agent defines its own individuality and actively regulates
its interaction with the environment according to what it needs to survive.
[Hamon et al. (2025)](https://doi.org/10.1126/sciadv.adp0834)
searched for rules in a cellular automaton under which moving patterns
formed and maintained their integrity despite obstacles. Their test of
sensorimotor agency requires no explicit deliberation. Both our
[baseline](../../model/ODD.md#2-entities-state-variables-and-scales) and
the proposed [shared population](../decisions/0004-emergent-roles.md)
start with distinct individuals. Only the latter asks how roles emerge.

**What counts as planning?** In a two-step task,
[Akam, Costa and Dayan (2015)](https://doi.org/10.1371/journal.pcbi.1004648)
simulated a learner that used the previous reward and its location as
cues for the next choice. It reproduced a pattern commonly attributed to
planning without evaluating future actions. A similar ambiguity arises
when a bird returns to a [remembered site](../concepts/C014-prospecting.md).

**What evolved?** [Mugan and MacIver (2020)](https://doi.org/10.1038/s41467-020-16102-1)
found that the survival benefit of planning for simulated prey depended
on visual range and the arrangement of obstacles. They gave the prey a
choice algorithm and set its search budget. That comparison measures when
planning pays. [Marstaller, Hintze and Adami (2013)](https://doi.org/10.1162/neco_a_00475)
instead evolved controllers for a categorization task. They tracked how
much information internal states carried about the environment beyond
current sensory inputs. The capacity increased over generations; the
representations formed during individual lifetimes. This gives us a way
to distinguish the two timescales. Remembering an unseen feature still
leaves open whether the agent considers alternative futures.

## Egg rejection, abandonment and eviction

[Servedio and Lande (2003)](https://doi.org/10.1111/j.0014-3820.2003.tb00325.x)
modeled evolving egg characteristics and discrimination.
[Xu et al. (2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10693006/)
showed in their model how learning from previous egg encounters can select
for stronger mimicry and narrower host thresholds. This is a distinct
learning mechanism from juvenile learning of where to lay.

[Lyon (2003)](https://doi.org/10.1038/nature01505) found that egg recognition
and defenses substantially reduced the cost of conspecific parasitism in
American coots. [Servedio and Hauber (2006)](https://doi.org/10.1111/j.1420-9101.2006.01124.x)
compared the fitness of alternative ejection and abandonment strategies.
[Moskát et al. (2011)](https://doi.org/10.1007/s00265-010-1109-7) observed
desertion after 18% of successful ejections in their great reed warbler
sample. Their experiment supports an explanation based on diminished clutch
value; the percentage is not a general parameter for birds or for our model.

Foreign laying and later removal of host offspring can be distinct events.
[Anderson et al. (2009)](https://doi.org/10.1371/journal.pone.0007725) measured
a temporary growth cost to cuckoo chicks carrying out eviction.
[Grim et al. (2009)](https://doi.org/10.1093/beheco/arp108) linked cup
steepness to eviction success. Parasites in some systems coexist with host
chicks; a permanently overwritten egg combines egg laying and host loss
into one event. The model can compare coexistence with a separate eviction
rule. [Riehl and Strong (2019)](https://doi.org/10.1038/s41586-019-0981-1)
observed repeatable differences among greater anis in their tendency to
parasitize after nest loss, including females that both nested
cooperatively and laid parasitically.

Other useful comparisons for later experiments: [Shaw et al. (2014)](https://doi.org/10.1002/ece3.1243)
on responses to nest loss, [Davies, Kilner and Noble (1998)](https://doi.org/10.1098/rspb.1998.0346)
on begging signals, and [Cliff and Miller (2006)](https://doi.org/10.1162/artl.2006.12.2.199)
and [Gaba and Ebert (2009)](https://doi.org/10.1016/j.tree.2008.11.005)
on evaluating historical opponents.

## Environmental inheritance and action

[Laland, Odling-Smee and Feldman (1999)](https://doi.org/10.1073/pnas.96.18.10242)
modeled how resource modification and independent renewal or depletion
can change selection. Their account of ecological inheritance motivates
tracking the effect of an earlier builder on later conditions. It does
not establish transmission of a learned design. In [E002](../../experiments/protocols/environmental-reconstruction.md)
we would distinguish copying, restoring a target through different actions
and simply moving to another site. Only the first two modify the site.

## Competition and appraisal

[Svanbäck and Bolnick (2007)](https://doi.org/10.1098/rspb.2006.0198)
manipulated stickleback density in enclosures and observed increased
among-individual diet variation at higher competition. Behavioral plasticity
can suffice. This motivates tracking ancestry before inferring evolutionary
divergence from variation in site use. [E003](../../experiments/protocols/competition.md)
instead proposes changing the frequency of a preference at fixed density.

[Marsella and Gratch (2009)](https://doi.org/10.1016/j.cogsys.2008.03.005)
describe a computational account of human appraisal in which changes in
interpretation can produce different response times. This offers an
alternative to assigning several emotional states by name. It does not show
that our simulated birds require any such mechanism. First compare a
[memoryless response to local cues](../concepts/C007-affective-deliberation.md)
with one that depends on previous events.

## Detecting and naming episodes

[Paranjape, Benson and Leskovec (2017)](https://doi.org/10.1145/3018661.3018731)
define temporal network motifs using ordered interactions. Their counting
problem suggests a way to compare repeated sequences after substituting
participant variables for IDs. A motif count cannot tell us whether actors
recognized one another. The [first proposed fixture](../../tests/placement-trace.md)
also needs placement identity because one turtle can represent several
successive reproductive attempts.

[Weinreb et al. (2024)](https://doi.org/10.1038/s41592-024-02318-2)
separate pose dynamics from tracking noise to recover behavioral units
from video keypoints. Our transitions are discrete; a corresponding risk
here is missing a within-tick event or mistaking scheduler order for a
tactic. Their work is a contrast in measurement, not a validation of our
proposed detectors.

For the [ethogram](../concepts/C010-emergent-ethogram.md), the
[W3C SKOS Recommendation](https://www.w3.org/TR/2009/REC-skos-reference-20090818/)
separates concepts, notations, preferred and alternate labels, scope notes
and semantic relations. We can borrow that distinction in Markdown. The
episode rule, examples and empirical checks are additional project records.
