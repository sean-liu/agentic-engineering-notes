# Reasoning Selection — Classification and Joint Selection

> Public projection 1 change notice: private integration locators were removed. Routing rules and standalone fallback semantics are retained.

At component entry, inherit the [parent early-decision boundary](../SKILL.md#early-decision-participation): frame substantive choices with CDJ before choosing; complete coverage before independent reliance. Same-envelope provisional contributions and completed current reuse avoid recursion. Settled mechanics remain direct.

**Parent:** `reasoning-strength-routing`  
**Component:** `reasoning-strength-routing:classification-and-joint-selection`

Load this component when a bounded slice needs a fresh or materially revised provider-neutral route classification. It owns `C*`, `R*`, material surface requirements, construction of the eligible set from current real execution-surface candidates supplied by current provider/runtime truth, deterministic compensation judgment, reachable-consequence classification, and joint selection of the portable route envelope. It does not own current provider model catalogs, a speculative surface catalog, capacity state, authority, lifecycle/currentness policy, or continuation storage.

## Bound the slice first

Resolve only what can change routing:

- exact task slice / phase;
- intended output and acceptance evidence;
- whether the output is preparation/candidate state or may become governing/current/accepted/authoritative for material reliance;
- applicable authority/approval boundary as a constraint, not a routing grant;
- evidence/data/tools/runtime state that must be reachable;
- reversibility and recovery path;
- next material consequence boundary, when one exists;
- deterministic validators / independent controls that are guaranteed before that boundary can be crossed;
- material interaction/supervision needs;
- context, latency, cost and capacity constraints; and
- whether current route/surface state can be observed or changed.

Do not classify an entire repository, Project, Skill, or long-running program at one level when phases differ materially.

If a governing capability exposes a current Operating Route Profile and the current slice is identifiable, use `operating-route-profiles.md` first. Reclassify here only when no applicable profile exists or current evidence exceeds/contradicts it.

## Classify reachable risk, not inherited parent risk

Assurance demand belongs to consequences that the **current bounded slice can actually reach**. A parent workflow, future phase, sibling task, review stage, later semantic acceptance, or downstream destructive tail may carry stronger risk without raising the current slice when decomposition has made that consequence inaccessible from current actions.

For each high-risk signal, ask:

- can this slice itself perform or authorize the destructive/security/privacy/external/authority-sensitive action;
- can this slice itself make semantic output governing/current/accepted/authoritative or otherwise eligible for material downstream reliance;
- can an error in this slice cross the isolated boundary before another guaranteed route reassessment, blocking deterministic validator, or independently sufficient acceptance/controller decision occurs;
- does the current slice lack evidence or validation needed to prove that isolation; and
- would a detected anomaly, failed control, scope transition, or consequence-boundary crossing reconnect the current work to the stronger-risk boundary?

When the answer is no and the isolation is explicit, keep the downstream risk on its owning later slice. For example, a frozen copy-only step with exact hashes, byte counts, reconstruction checks, and an explicit prohibition on cutover/deletion does not inherit the assurance floor of a later destructive prune solely because both belong to one migration. Likewise, evidence normalization or candidate rendering need not inherit the floor of a later semantic acceptance decision when the prepared output cannot become governing before an independently sufficient acceptance boundary.

This is not permission to down-route by relabeling work. If the current slice can cross the destructive/semantic boundary, owns the consequential approval, has ambiguous authority/currentness, lacks adequate isolation/validation, or encounters a manifest/reconstruction/worktree/evidence anomaly that makes the boundary uncertain, reclassify the smallest affected slice immediately. A `draft`, `candidate`, or `provisional` label is not isolation if downstream consumers may already rely on the output or the current actor can bypass the gate. Deterministic checks compensate only for properties they actually verify.

## Consequence boundaries and reachable consequence horizon

A **consequence boundary** is an observable workflow/capability phase boundary before the next bounded slice may either:

- make semantic output governing, current, accepted, authoritative, promoted, or otherwise eligible for material downstream reliance under its natural owner; or
- apply a materially irreversible, destructive, externally propagated, authority-sensitive, privacy/admissibility-sensitive, correction/currentness-changing, or evidence-erasing state transition.

The boundary does not assign a universal high route. It marks where the next consequence-bearing slice must be selected or freshly classified and then pass active-route sufficiency.

For the current slice, classify its **reachable consequence horizon** qualitatively:

> the maximum material consequence an error in this bounded slice can cause before the next guaranteed route reassessment, deterministic validator, or independently sufficient acceptance/controller boundary can prevent, reject, contain, or recover it.

A control counts as guaranteed compensation only when materially applicable properties hold:

- the current slice cannot bypass it;
- it executes before output becomes governing/current/accepted or before an effect becomes materially irreversible/relied upon, unless proven containment/recovery keeps the consequence bounded;
- it directly checks the relevant failure property, or an independently route-sufficient owner receives enough faithful/current evidence to make the acceptance decision;
- failure blocks the transition rather than merely records a warning; and
- the control's authority, source fidelity, currentness, and execution path are available.

A promised later review, optional reviewer, post-publication audit, generic test suite, reversible Git history, or compressed handoff is not automatically compensation. Rollback of bytes does not necessarily reverse semantic propagation, downstream adoption, privacy exposure, evidence erasure, or authority confusion.

Do not create a scalar damage score, global risk registry, or persisted consequence-state schema. The horizon exists only to classify the bounded slice and decide whether lower-cost decomposition is truthful.

## Latent cross-contract review

At initial classification and before acceptance of a new or materially changed composed
boundary, judge whether all of these pressures coincide:

- the current slice can make reusable/shared authority, automatic durable mutation,
  admission/suppression, provenance, claim/currentness or lifecycle meaning governing,
  or reach another comparably material composed consequence;
- correctness depends on interaction among independent natural owners/contracts, such
  as due versus write readiness, required versus conditional dependency, ordinary versus
  delegated authority, or operation-local versus source/controller completion; and
- a material interaction failure can escape the guaranteed controls before that
  consequence. Each owner may look locally coherent while the system invariant fails;
  a scenario/oracle may omit the actual dependency/resource wiring or collapse states
  whose difference matters to acceptance.

This is qualitative routing judgment, not an owner-count threshold, Boolean simulator
or new admission algebra. Identify the actual composed invariant and the property the
checks do or do not reach. Silent/self-consistent failure and prior late discoveries
strengthen that assessment; no known counterexample or prior incident is required.
Uncertain material coverage calls for the smallest evidence/contradiction review before
crossing, not a guessed sufficient result or a scan of unrelated contracts.

When this pressure survives decomposition, select a **contradiction-seeking review slice**:

1. Require integrative capability (`C3` or, only when its definition applies, `C4`) and
   `R4` assurance for the unblocked material acceptance consequence. Lower preparation
   may retain its own sufficient floor only behind a real acceptance/control boundary.
2. Make review inputs and controls explicit: current interacting owners, the affected
   invariant, ordinary and conditional paths, and evidence that reaches the composed
   claim. Seek a case where each local rule passes but their combination fails. The
   natural review/engineering owner performs that work; RSR selects its route and
   required evidence, not domain correctness or acceptance.
3. If the slice already carried `C4/R4`, do not invent a higher class or assume its label
   discharged these constraints. Reassess the actual executor, evidence and review
   method. A currently sufficient executor may perform the distinct review slice when
   independence is not required; otherwise obtain the required independently sufficient
   review. Change model/effort/surface only through current projection and observability.
4. Missing required evidence is not repaired by stronger reasoning. Keep acceptance
   blocked, obtain the evidence, or return a proposed narrower claim to its natural
   owner. A mapping to a stronger provider label alone never establishes sufficiency.
5. Resolve the review before the first such acceptance/effect. If initial design itself
   can cross that boundary, route it accordingly from the start. A lower-cost design
   pass with an enforced later review may remain lower; optional post-publication review
   is not that gate. Afterwards reclassify deterministic application/readback and
   unrelated work independently; execution packaging does not make review strength sticky.

### Match assurance to the composed claim

Distinguish three non-interchangeable evidence relations:

- **Semantic scenario/oracle coverage** checks intended outcomes and counterexamples.
- **Structural verification of actual owner/dependency wiring** resolves the current
  resources, descriptors, links and required/conditional paths used by that outcome.
- **Provider/runtime natural-use realization** observes whether the actual runtime
  performs the behavior under the claimed conditions.

A proxy need not reproduce the whole system. It compensates only when its abstraction
preserves the specific property being claimed and the guaranteed control reaches that
property. A model that replaces owner distinctions with input booleans can pass while
the canonical wiring contradicts them. Direct wiring checks, in turn, do not prove
model adherence or provider realization. Require only the evidence relations material
to the current acceptance claim; neither every strong review nor every source change
requires all three.

### Keep ordinary work on its sufficient route

Architecture, fleet/shared Skill identity, many files, durable writes or multiple owners
alone do not trigger this review. Ordinary design with explicit alternatives and bounded
tradeoffs may remain `C3/R3`; a one-owner refactor with direct implementation tests,
settled schema/readback/migration, or an isolated worker behind a sufficient parent gate
keeps its own lower floor. An unchanged composition with current property-reaching
assurance may reuse that evidence. A cheap exact-path check can close a structural
uncertainty without creating a new semantic review. Reopen only when the composed
invariant, evidence reach, authority, control or reachable consequence materially changes.

## Capability demand

Use the smallest sufficient class.

### `C1 — mechanical`

Narrow transformation/execution where procedure and verification are explicit, ambiguity/dependencies are low, and failure is cheap/reversible or structurally isolated before a consequence boundary.

Typical examples: deterministic formatting/extraction, applying an already-decided bounded change, fixed checklist execution, exact mechanical validation.

### `C2 — bounded-judgment`

Local interpretation or ordinary tradeoffs inside a clear contract with bounded state/authority.

Typical examples: selecting among known implementation strategies, reproducible debugging with good observability, small consistent-source reconciliation, edge-case review under explicit requirements.

### `C3 — integrative-synthesis`

Broad context integration, semantic reconciliation, interacting systems, nontrivial boundaries, or incomplete/conflicting evidence.

Typical examples: multi-owner synthesis, cross-capability boundary resolution, high-impact migration planning, mechanism-vs-claim evaluation.

### `C4 — frontier-judgment`

Novel/underspecified reasoning with high ambiguity, material evidence conflict, difficult falsification, or system-level consequences that cannot yet be bounded through decomposition and verification.

Typical examples: foundational architecture with unresolved ownership/epistemic boundaries or first-pass reusable capability design with wide propagation risk.

Do not use `C4` merely because work is important, large, or expensive. Decompose first.

## Deliberation / assurance demand

Choose independently from capability demand.

### `R1 — light`

Direct procedure, little branching, strong deterministic verification, low reachable failure cost.

### `R2 — standard`

Several ordinary decisions/edge cases under a clear contract; mistakes are readily detected/repaired or blocked before consequential crossing.

### `R3 — deep`

Material tradeoffs, interacting constraints, ambiguous evidence, difficult edge cases, or costly rework require deliberate comparison, counterexample search, and explicit validation design.

### `R4 — assurance-critical`

Failure may have materially uncontained destructive, security/privacy-sensitive, authority-integrity damaging, difficult-to-recover, or unsupported semantic acceptance/propagation consequences; or a claim requires adversarial review/strong evidence before action. External visibility alone is not a universal R4 trigger: classify its actual reachable consequence and containment, while preserving a fresh exact-slice check at every material crossing.

`R4` is an assurance floor, not execution permission. It may require independent review, explicit confirmation, dry run, rollback proof, or another control in addition to stronger deliberation.

## Semantic resolution bands — taxonomy `rsr-cr/2`

The four parent C/R definitions above remain valid coarse envelopes. At a fresh
classification, refine an overloaded parent when the distinguishing fact can change
eligible execution, deliberation, evidence acquisition, review or decomposition. These
bands are semantic constraints, not an ordinal model ladder or a promise of lower cost.
Do not infer a band from a task noun, owner count, selected provider or successful outcome.

| Parent | Refined demand | Boundary discriminator | Example / counterexample |
| --- | --- | --- | --- |
| C3 | `C3-I` — closed-frame integration | Material meanings, owner obligations and acceptance frame are settled; the hard work is integrating interacting facts/contracts within that frame. | Reconcile several accepted interfaces against a fixed invariant. Having many files alone remains C1/C2; a missing acceptance meaning defeats I. |
| C3 | `C3-O` — open-frame synthesis | A material meaning, explanation, requirement or reconciliation frame must be formed or selected before a bounded solution can be accepted; established methods and a bounded decision still exist. | Compare competing cross-system explanations or reconcile incompatible owner requirements. A missing exact file is acquisition, not automatically O; genuinely unbounded novelty remains C4. |
| R3 | `R3-S` — systematic depth | Deliberate comparison is substantial, but the relevant alternatives/properties and a credible discriminating oracle can be bounded for this slice. | Examine interacting cases under a frozen semantic oracle. Ordinary local edge cases remain R2; an enumerated list with a disputed oracle does not earn S. |
| R3 | `R3-X` — exploratory depth | Material counterexamples, hypotheses, search space or oracle adequacy are not yet bounded; the slice must discover/falsify them, not only traverse a known set. | Seek an omitted composed failure or discriminate competing causal hypotheses. Repeating a checklist or running more cases against the same wrong oracle is not X. |

I/O describe the semantic frame; S/X describe deliberation. They are independent:
closed-frame integration can require exploratory counterexample search, while an
open-frame choice among a bounded set of meanings can have systematic deliberation.
Neither suffix is a numerical magnitude, automatic downgrade/upgrade, or provider effort.
C1, C2 and C4 receive no additional bands in this revision: no independent boundary was
earned that requires another compact class rather than their existing slice constraints.

### R4: retain critical assurance and resolve deliberation separately

`R4` remains the complete assurance-critical parent, including its adversarial-review
trigger. When deliberation can affect mapping, accompany R4 with
`deliberation=light | standard | systematic | exploratory | unresolved` and the exact
required assurance/control properties. These depth meanings are the cognitive-operation
parts of R1, R2, R3-S and R3-X, respectively; their low-risk/containment conditions are
NOT imported into R4. For example, a settled critical verification may need systematic
comparison plus independent evidence; finding an unknown authority escape may need
exploratory deliberation plus the same critical control. Neither is discharged by a
stronger model label. A light/standard qualifier never waives R4 or proves that a cheap
executor is eligible. The complete package must still meet every critical requirement.

If controls actually contain the critical consequence so R4 no longer applies, freshly
classify that different slice; do not silently remove R4 while keeping the same horizon.
If a required depth or assurance fact is missing, preserve `unresolved` and withhold any
mapping whose sufficiency depends on guessing it. The existing latent cross-contract
review still requires its contradiction-seeking work and R4 before the unblocked
consequence; a known frame or systematic qualifier cannot bypass that review.

### Selection, uncertainty and transport

1. Select the parent from current facts, then the smallest supported refinement. C3 or
   R3 without a supported discriminator remains the corresponding candidate set
   `{C3-I, C3-O}` or `{R3-S, R3-X}`, not the first or presumed cheaper member.
2. If a phase contains inseparable I/O or S/X demands, retain the union and all material
   constraints, or decompose only with a real transition owner. No numerical averaging.
3. Use current provider evidence to compare complete eligible packages for that refined
   demand. A current projection may map both bands to one route; that does not collapse
   their meanings or authorize inventing another selectable model/effort. A different
   package may change evidence acquisition, review or compensation rather than model.
4. Preserve taxonomy provenance, material bands, R4 depth and assurance through profiles,
   active checks, continuation and provider mapping as parts of the existing portable
   floor. An old profile still supplies a coarse envelope; refine only when material.
   Mapping-only with a recoverable refined floor does not load this component or history.
5. A consumer with parent-only enum fields may keep C3/R3/R4 in those fields and carry
   the material refinement in its existing supported requirement/provenance text. Never
   insert new enum values or undeclared fields. If its representation cannot retain the
   required distinction, use a faithful owner-native handoff or stop the affected mapping;
   silently stripping a material suffix is not backward compatibility.
6. A changed source, profile, taxonomy or discriminator invalidates only the affected
   classification/mapping. Preserve the original event-time record. A band is not sticky
   across worker, acceptance and deterministic-application boundaries.

### Historical interpretation

Taxonomy `rsr-cr/1` denotes the four-parent meanings pinned by the 0.16.1 baseline;
`rsr-cr/2` adds these refinements without retroactively changing those parents. Older
RSR revisions require their own immutable definitions and a proven compatible edge;
matching label spelling alone does not establish the same taxonomy. Unknown/future or
conflicting event-time authority is `UNMAPPABLE`, not a nearest-grade guess.

For a qualified old record: interpret its event-time contract, recover only facts
supported at that time, then map C1/C2/C4 and R1/R2 exactly; map C3 and R3 to their band
sets unless those facts select a member; retain R4 with its assurance and unresolved
depth unless contemporary evidence resolves depth. Keep recorded and normalized labels,
versions and uncertainty separate. Later outcome/provider knowledge cannot supply old
facts. Preserve prior edges when future versions extend lineage. Cold validation
evidence retains immutable endpoints, relations, examples and replay limits.
Historical grades remain bound to their observed taxonomy.

## Task-family discriminators, not a lookup table

Classify the actual operation, uncertainty and consequence, not a noun such as coding,
review, migration or publication. The same family can contain a C1/R1 mechanical leaf,
C2/R2 bounded judgment, C3/R3 integration, and a separately triggered R4 consequence.
These are conditional examples from the class definitions, not empirical model grades.

- Exact source extraction is not requirement interpretation; interpretation is not
  stakeholder objective or acceptance formation. Fidelity checks cannot decide intent.
- Frozen transformation/patch application is not ordinary implementation or architecture/
  ownership design. Hashes and builds cannot decide data meaning or authority.
- Debugging with a reproducible local failure differs from poor-observability causal
  diagnosis. A stronger route cannot manufacture absent logs or source facts.
- Test execution is not test/oracle design, failure waiver, semantic review or acceptance.
  Repeating a model's answer or sharing its premise does not establish independence.
- Exact approved publication/readback is not the decision that the artifact is correct,
  authorized or ready to become governing. History-copy mechanics are not the decision
  that retirement/closeout predicates and all required returns are satisfied.
- Ordinary cross-owner wiring is not automatically latent consequential composition
  review. First-broken-boundary evidence acquisition is not irreversible recovery.

Reclassify when a supposedly fixed contract needs interpretation, a gate is absent or
bypassable, evidence/currentness changes, or residual consequence escapes the claimed
horizon. A real capability-owned profile may compress proven examples; taxonomy alone
creates neither a profile nor a mandatory new Skill. Full conditional examples and
falsifiers are cold validation evidence, not a required routing table.

## Classify execution-surface requirements

Surface is not `S1-S4`. Evaluate only material constraints.

### Evidence / state locality

- Where do authoritative files/history/sessions/logs/data/private state live?
- Can another surface retrieve an equivalent bounded representation without material semantic loss or reconstruction cost?
- Is transfer prohibited, unsafe, expensive, or context-heavy?

### Tool / environment fidelity

- Which surface has the required filesystem, compiler, test runner, browser, connector, device, sandbox, deployment target, or provider action?
- Does validation require the real target environment?

### Interaction topology

- Does rapid user/agent co-reasoning materially improve the slice?
- Or is the work bounded, evidence-heavy, mechanically verifiable, batchable, or suitable for autonomous execution?

### Authority / credentials / privacy / data movement

- Which surfaces may actually read/mutate the needed state?
- Are credentials/private state available only on one surface?
- Would transfer violate governing constraints?

Surface eligibility constrains execution; it never broadens authority.

### Latency / context / quota / cost

Use only after semantic/assurance/surface eligibility floors are met. A nominally cheaper route is not cheaper if hydration, supervision, repair or revalidation erases the benefit.

## Obtain the current real execution-surface candidates

Use the [runtime component's candidate-discovery slice](runtime-projection-and-capacity.md#discover-current-execution-surface-candidates)
for the exact target identity and current projection/direct evidence; do not load its
optional forecasts. It owns acquisition/currentness of real candidates, including unknown
and temporary-unavailability distinctions. This component owns only requirement comparison,
eligible-set construction and portable joint selection from those candidates. A new real
projection needs no portable semantic change or global surface registry.

## Keep neighboring route facts orthogonal to surface identity

Consume Agent Project Surface for target identity,
capability and evidence interpretation. Keep RSR's requirement comparison and route
eligibility here; role, transition and completion facts stay with their existing owners.

## Build only the current eligible set

For each current real candidate obtained above, classify it as:

- `eligible` — meets all material requirements;
- `eligible-with-compensation` — one bounded deficiency is covered by explicit retrieval, validation, supervision or handoff without dropping below the floor; or
- `ineligible` — lacks a material evidence/tool/authority/environment property that cannot be safely compensated.

Stop once the current candidate set is sufficient for route selection. Do not enumerate theoretical surfaces or import pseudo-surfaces from role, target-layer, transition, evidence-condition, disposition, or uncertainty vocabulary.

## Evaluate routing signals proportionately

Use only material signals:

- scope breadth/dependencies;
- ambiguity in goal/input/owner/acceptance/evidence;
- causal/logical depth and edge cases;
- reversibility, rollback quality, failure cost and blast radius;
- semantic acceptance/currentness/propagation boundary;
- security/privacy/credential/destructive/authority/external-visibility boundaries;
- deterministic validation reach and whether the control is guaranteed before consequence crossing;
- evidence/tool/environment locality;
- interaction and supervision burden;
- context limits;
- measured performance on comparable work;
- latency/quota/cost/capacity; and
- phase/task type.

Apply each signal to the bounded slice after the reachability check above; do not import blast radius merely because it exists elsewhere in the parent workflow.

Observed outcomes outrank prestige assumptions. When evidence is weak, preserve uncertainty and define a rerouting trigger.

## Deterministic / independent compensation

A lower capability/effort or less-natural surface is acceptable only when:

- task contract is explicit;
- required evidence/tools remain reachable without material loss;
- important failure modes are covered by deterministic or independently inspectable checks;
- any consequence boundary remains structurally unreachable until the compensating control runs and blocks failure;
- action is reversible or has proven recovery for the consequence actually reachable;
- authority remains enforced; and
- comparable evidence supports the route.

Useful compensators may include schema validation, compilation, unit/integration tests, replayable dry runs, checksums, static analysis, bounded context export, apply-time revalidation, or independent review **only where they satisfy the guaranteed-control properties above**.

Never count a test for properties it does not test, an optional review as a blocking gate, a compressed summary as equivalent to missing high-fidelity evidence, or byte-level reversibility as proof that semantic/privacy/authority consequences are recoverable.

### Check property reach, not the presence of tests

For each material claimed compensator, bind the exact subject/generation and intended
property, the oracle and its relevant independence, actual input/environment coverage,
execution evidence, unavoidable blocking before the consequence, and the residual risk.
An unknown required conjunct withholds compensated admission. Use the existing conditional
PCA composition when this is nontrivial; do not duplicate its truth tables or build a DSL.

UT checks specified behavior on covered cases; integration checks exercised interfaces;
static/type/build checks their analyzable or compilation properties; hashes/readback
payload and observed state identity. CI supplies execution and enforcement only when the
actual relevant workflow/ref/effect path cannot bypass its failure. A process that ran
and failed is not a blocking gate if the effect can still occur. Source-only equality
cannot prove a coupled source/claim/ref snapshot stayed current.

Oracle validity, coverage, actual wiring/enforcement and semantic acceptance are separate.
More cases against a shared wrong premise do not establish the intended requirement.
None of these checks inherently supplies missing stakeholder meaning, source authority,
privacy consent, target identity, data semantics or untested composed behavior. Reversible
bytes do not necessarily reverse disclosure or propagated acceptance. Stronger deliberation
also cannot supply unavailable facts or permission.

Public benchmarks or sandbox examples may calibrate a bounded claim only with their
population, comparator, measurement, uncertainty and non-claims. They are not portable
semantic authority or proof of actual lower-provider reliability. Scenario correctness,
resource wiring and authentic runtime behavior remain different evidence relations.

Record the ordinary unconstrained route before any later policy-induced compression.
Genuine decomposition or established controls can change the bounded task's residual
need; a budget preference or promised future compensator cannot. A proposed different
package must preserve the original comparison and pass its own current property checks.

## Select the portable route jointly

After `C*`, `R*`, assurance and material surface requirements are known and current real candidates have been obtained:

1. eliminate ineligible current candidates;
2. retain eligible/compensated current candidates and the exact compensators;
3. choose the least-cost eligible **portable** route that satisfies the semantic/assurance floor with the smallest reconstruction/supervision burden;
4. when routes are materially close, prefer the one keeping authoritative evidence and validation closest to execution; and
5. emit the portable floor plus current-candidate/eligibility truth to `runtime-projection-and-capacity.md` when a current provider/runtime mapping or capacity disposition is required.

Do not hard-code `surface -> model -> effort` or `model -> surface -> effort`; constraints can originate on any axis.

## Outputs

Return only what downstream routing needs:

- bounded slice / phase;
- preparation/current/acceptance status when material;
- `C1-C4` and any material C3-I/C3-O refinement or candidate set;
- `R1-R4` and any material R3-S/R3-X refinement or candidate set;
- taxonomy provenance and material R4 deliberation qualifier (unknown stays unresolved);
- material assurance constraints;
- material surface requirements;
- current execution-surface candidates plus their projection/direct-observation source, or `unknown`;
- reachable consequence horizon and next consequence boundary when material;
- exact guaranteed blocking control / compensator when claimed;
- eligible / eligible-with-compensation set;
- selected/preferred semantic execution surface or surface properties;
- execution role, target layer, transition topology, or evidence/acceptance condition only when material and kept orthogonal to surface identity;
- uncertainty / rerouting triggers; and
- whether runtime mapping/capacity resolution is still needed.

Provider model/effort names are not part of this component's portable result.

## Reverse checks

Verify that:

- task was decomposed before escalating by importance/size;
- high-risk parent/future/sibling work did not raise the current slice unless that consequence is actually reachable or its isolation is uncertain;
- a preparation label was not mistaken for structural non-acceptance/non-current isolation;
- the reachable consequence horizon stops only at a guaranteed property-reaching blocking control, not a merely intended later review;
- a gate/anomaly/consequence crossing that reconnects stronger risk triggers reclassification rather than preserving a cheap route by inertia;
- C/R axes stayed independent;
- surface was not treated as prestige;
- current surface candidates came only from current provider/runtime projection truth or stronger direct runtime observation rather than a portable/historical/hypothetical catalog;
- execution role, runtime/controller target layer, cross-surface topology, evidence/acceptance condition, deferred posture, and unresolved/unknown state were not treated as peer surfaces;
- a newly real projected surface can participate without adding its name to portable semantics;
- authority was not manufactured from execution placement;
- temporary capacity did not rewrite semantic demand or invent substitute surfaces;
- compensation reaches the claimed failure modes and crossing boundary;
- provider labels did not enter portable classification; and
- a current capability profile was not ignored/flattened when it already bounded the slice.
