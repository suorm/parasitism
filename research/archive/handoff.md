# Context Handoff & Collaboration Protocol for Astra

> Historical handoff from before Phase 1. The author clarified that this is
> independent research. The current record is the [research index](../README.md);
> working instructions are in [AGENTS.md](../../AGENTS.md).

## 1. Background & Scientific Vision of the Thesis
- **Author's Context:** Master's student in Artificial Intelligence specializing in **Autonomous Agents / Multi-Agent Systems (MAS)**.
- **Origin of the Repository (`suorm/parasitism`):** Originally created around 2012 (pre-GANs) as a NetLogo 5.3 agent-based model exploring **Brood Parasitism (Cuckoo-Host co-evolution)**, the **Red Queen Hypothesis**, Dawkins' **Extended Phenotype** (nests as environmental artifacts used for imprinting), and the evolutionary emergence of **Advanced Persistent Threats (APTs)** via host specialization (*gentes*).
- **Modern AI Framing (Thesis Bridge):**
  - The model acts as an **evolutionary adversarial testbed** (conceptually akin to evolutionary GANs and co-evolutionary multi-agent systems).
  - **Host Agents** = Defender/Guardian agents that imprint on legitimate artifacts/data and filter out anomalies.
  - **Parasitic Agents (Cuckoos)** = Deceptive/Adversarial agents that mimic legitimate environmental artifacts (analogous to indirect prompt injection, poisoned RAG context, or stealthy tool-call manipulation) to survive and propagate undetected.
  - **Scope Guardrail:** Keep the biological inspiration strictly as clean **agent-level computational abstractions**. Avoid drifting into molecular-level or multi-scale biological simulations (e.g., modeling avian ZW chromosomal biochemistry in detail); keep the thesis squarely focused on **AI Agents, Co-evolution, and Multi-Agent Systems**.

---

## 2. Current State of the Repository
- **Phase 0 (`chore/upgrade-to-netlogo-7`) is COMPLETE:**
  - Legacy NetLogo 5.3 files are preserved at Git tag `legacy-netlogo-5.3`.
  - The model has been migrated to **NetLogo 7.0.4** (`demo.nlogox` + updated arrow `->` syntax in `.nls` files).
  - A headless regression smoke test (`phase-0-smoke` in `experiments/regression.xml`) has been established to verify behavioral equivalence across branches.

---

## 3. Agreed Git Branch Roadmap (Next Steps)

### Phase 1: `fix/logic-and-typo-bugs` (Immediate Next Step)
Fix scientific and runtime bugs discovered during code audit:
1. **Swapped Nest Timers:** In `host-learn-nest-type` (`host.nls`) and `parasite-learn-nest-type` (`parasite.nls`), `occupation-time` and `deterioration-time` are swapped during assignment.
2. **Wrong Variable Mutation:** In `parasite-egg-mutate` (`parasite.nls`), the lower-bound guard for `parasite-maturity-time` mistakenly sets `host-maturity-time 1` instead of `parasite-maturity-time 1`.
3. **Reproduction Cycle Floor:** Align the minimum `reproduction-cycle` mutation bound to `>= 2` for parasites (matching hosts, avoiding 1-tick runaway loops).
4. **Zero-Tolerance Floor:** Allow `host-tolerance` and `parasite-tolerance` mutations to reach `0` (strict zero-error discrimination) rather than clamping at `1`.
5. **Diversity Normalization & Extinction Guard:** In `nest-diversity`, `host-diversity`, and `parasite-diversity`, add `if count < 2 [ report 0 ]` to prevent division-by-zero on extinction, and divide by the bitstring length `L` (in addition to `floor(N^2 / 4)`) so diversity is properly normalized to `[0, 1]`.

### Phase 2: `refactor/extract-utils-and-dry`
- Create `utils.nls` and include it in `demo.nlogox`.
- Unify `*-hamming` and `*-compare-similar` into `hamming-distance [list1 list2]` and `is-similar? [item1 item2 tolerance]`.
- Extract generic bounded mutation `mutate-bounded [val min-val max-val]` and shared movement `agent-random-walk [step-size steering-amount]`.

### Phase 3: `refactor/state-machine-dispatch`
- Replace deeply nested `ifelse` chains in `*-operate` procedures with clean state dispatch (`run` or flat conditionals) and remove redundant state self-assignments.

### Phase 4: `refactor/genome-and-inheritance`
- Abstract the 11+ manually copied agent attributes across `host-lay-egg`, `parasite-lay-egg`, and `parasitic-egg-crack` into a clean trait-list/genome structure.
- Replace `carefully [ ask n-of 2 ... ] [ ask n-of 1 ... ]` in `parasite-lay-egg` with idiomatic `ask up-to-n-of 2`.

### Phase 5: `perf/diversity-and-memory-leaks`
- Unify the three `O(N^2)` diversity reporters into a single parameterized reporter and evaluate at configurable tick intervals.
- Guard `create-nest-parasite-link-with` in `parasite-random-walk` with `if not link-neighbor? myself`.

### Phase 6 (Thesis Research Extensions — Post-Refactoring)
Once the baseline codebase is clean, modular, and verified, explore the core Master's thesis experiments:
- **Genotype (DNA Bitstrings) vs. Phenotype & Crossover (`feat/genotype-phenotype-and-crossover`):**
  - Introduce sexual reproduction (mate selection + genetic crossover) for hosts to test whether recombination accelerates defense under Red Queen pressure compared to asexual mutation alone.
  - Optionally model asymmetric maternal inheritance for parasites (analogous to avian W-chromosome *gentes*: `egg-type` inherited maternally with mutation only, while behavioral/cognitive traits undergo crossover).
- **Advanced State Representation & Cognitive Learning (`feat/cognitive-recognition`):**
  - Upgrade from static one-shot imprinting and hard Hamming thresholds to **Bayesian belief updating** (or RL/neural classifiers) and **probabilistic/soft rejection thresholds** (e.g., sigmoid over distance) to study perceptual uncertainty and arms-race dynamics.

---

## 4. How Astra Should Collaborate With Me
1. **Strict Branch & Verification Discipline:** Work strictly one branch at a time. After implementing changes on a branch, run the headless BehaviorSpace regression test (`phase-0-smoke` or updated equivalents) to confirm zero runtime errors and explain any expected metric shifts before I merge to `master`.
2. **Socratic & Thesis-Oriented Guidance:** Help me connect every architectural or algorithmic decision back to **research questions, measurable hypotheses, and evaluation metrics** (e.g., population stability, host-parasite specialization/diversity, convergence speed, evolutionary arms-race cycles) suitable for an AI Master's thesis.
3. **Idiomatic NetLogo 7.0.4 Craftsmanship:** Teach and apply clean NetLogo 7 design patterns (anonymous procedures `->`, task-based reporters, clean breed separation, decoupled plotting/metrics) so the codebase serves as a reproducible, publication-grade research artifact.
4. **Keep Scope Grounded:** Proactively push back if an idea adds biological/molecular complexity that does not serve the core AI/Multi-Agent research question.
