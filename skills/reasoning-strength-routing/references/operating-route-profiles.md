# Reasoning Selection — Operating Route Profiles

At component entry, inherit the [parent early-decision boundary](../SKILL.md#early-decision-participation): frame substantive choices with CDJ before choosing; complete coverage before independent reliance. Same-envelope provisional contributions and completed current reuse avoid recursion. Settled mechanics remain direct.

**Parent:** `reasoning-strength-routing`  
**Component:** `reasoning-strength-routing:operating-route-profiles`

Use this component when a current governing capability declares a provider-neutral **Operating Route Profile**. It owns profile consumption, optional consequence-gate interpretation, and slice selection, not the capability's substantive work and not provider-specific model mapping.

## Purpose

A mature capability may have a repeated base/worker or preparation path that is materially cheaper than rare semantic exceptions, consequence-bearing acceptance/effect slices, or independent review. A profile prevents the entire invocation from inheriting its strongest possible route.

A profile may define, only as far as real use has earned:

- **base / worker slice** — recurring work with a provider-neutral `C*`/`R*` envelope and material surface requirements;
- **exception / escalation gates** — observable semantic/evidence/authority/assurance/surface conditions that terminate the base slice;
- **review / calibration slice** — separately invoked audit/benchmark/acceptance/calibration whose stronger floor must not become the worker floor;
- **transition / completion-controller slice** — when the same workflow must interpret worker acceptance, advance to another phase, reconcile a returned disposition, publish/retire state, or decide broader completion after the worker ends;
- **consequence gate** — an observable boundary that ends a lower-cost preparation/worker slice before output may become governing/current/accepted/authoritative for material reliance or before a materially irreversible, destructive, externally propagated, authority/privacy/admissibility/correction/currentness-changing, or evidence-erasing effect may occur; and
- **return rule** — whether later work returns to base after exception/review/consequence resolution, transitions to a controller/acceptance slice, or needs a fresh floor.

Profiles are optional decomposition evidence. Do not force every capability to invent one for symmetry, and do not add a mandatory `semantic_publication_floor`, producer/preserver type, irreversible-effect class, damage score, or new selected-slice enum. A capability may preserve controller/consequence ownership through its ordinary lifecycle contract without naming a dedicated profile field.

## Resolve current profile authority

1. resolve the current capability and current profile from governing authority;
2. do not use remembered/capture-time profile wording when a newer current owner exists;
3. identify the actual current operation/slice before assigning an invocation-wide floor;
4. treat the profile's base envelope as evidence, not permission to ignore harder current facts or a due consequence boundary; and
5. if no current profile exists, return to ordinary classification.

Provider model names, effort labels, quota tiers, UI settings and product-specific defaults must not appear in the portable profile. They remain runtime projection data.

## Select the active profile slice

Use the smallest profile slice that matches current work:

- ordinary repeated worker/preparation work -> base/worker when its output remains structurally inside that slice's allowed consequence horizon;
- an observed listed gate -> exception;
- explicitly invoked audit/benchmark/acceptance/calibration -> review;
- worker acceptance while the same workflow still owns required transition/reconciliation/publication/retirement/closure judgment -> transition/completion-controller when defined, otherwise fresh classification of that next slice;
- a declared consequence gate -> stop the current worker/preparation slice, select the existing next `review | transition-controller | exception | other` slice when the profile already models it, otherwise freshly classify the exact consequence-bearing slice; or
- an unmodeled but materially different operation -> classify dynamically rather than forcing it into a profile bucket.

A future or possible exception/review/controller/consequence slice does not raise the current base slice. But base-slice completion does not erase a required later controller or consequence reassessment merely because both occur in one invocation.

## Compare profile envelope with current evidence

After selecting a slice:

1. recover the profile's portable `C*`/`R*`, assurance and surface requirements;
2. recover any material consequence-gate constraints and guaranteed control/acceptance owner that keeps the prior slice isolated;
3. raise the floor when current ambiguity, evidence conflict, assurance, privacy, authority, currentness, consequence reach, or surface requirements exceed the profile;
4. never lower below current evidence merely because the profile was once validated;
5. if the profile is stale/contradicted/missing an actual failure mode or consequence path, route the current slice through fresh `classification-and-joint-selection.md`; and
6. preserve the mismatch as capability-evolution/dogfood evidence when useful.

Do not redefine the capability profile from one anomalous invocation. Profile evolution belongs to the owning capability.

At a new/changed composed consequence boundary, the
[latent cross-contract review classifier](classification-and-joint-selection.md#latent-cross-contract-review)
also applies when no contradiction is yet visible. An apparently settled profile cannot
substitute for property-reaching assurance. Reuse an earned existing review slice when
it covers the interaction; otherwise classify only that missing review. This does not
create a mandatory shared-authority profile or raise isolated worker floors.

## Decomposition and transition ownership

A profile is safe to use for a cheap worker only when the capability's broader lifecycle remains coherent after that worker ends.

At worker acceptance, establish one of these truths before treating the decomposition as complete:

1. **worker-only horizon** — the worker genuinely owns no required parent completion, return, reconciliation, publication, retirement, acceptance, or other consequence-bearing responsibility;
2. **separate sufficient controller** — another already-designated controller owns the next required slice and is independently route-sufficient; or
3. **deterministic guarded transition** — a deterministic handoff/gate guarantees that control reaches the next required slice and that slice will be route-checked before substantive judgment, consequence crossing, or completion claims.

Otherwise, the same invocation/continuation remains the controller. Worker acceptance is a profile/phase transition, the next required controller slice must be selected or freshly classified, and `active-route-sufficiency` runs again before controller work.

Do not solve this by raising every worker to the controller's floor. The purpose is to preserve both truths: cheap isolated work remains cheap, and the workflow still reaches a sufficiently routed completion controller.

## Consequence-gate decomposition

A consequence gate is useful only when it makes a real lower-cost prefix structurally safe. The profile may describe:

- the observable gate condition;
- the preparation/worker output constraints that keep it non-current, non-accepted, non-authoritative, non-activating, or otherwise unable to trigger material downstream reliance;
- the next existing profile slice or fresh-classification requirement;
- the deterministic validator / independently sufficient controller / acceptance owner that the prior slice cannot bypass; and
- the return rule after the consequence-bearing slice resolves.

A gate is not valid merely because output is named `draft`, `candidate`, `staged`, or `provisional`. If the current worker can make the output governing, choose among semantic alternatives at publication time, bypass the acceptance owner, erase unique evidence, or otherwise cross the consequence boundary, that risk belongs to the current slice and must affect its floor.

Likewise, a semantically provisional **accepted conclusion** is not preparation merely because its confidence is qualified. For example, a Research Judgment disposition such as `PROVISIONALLY_SUPPORTED` is still governing claim meaning at its accepted narrowed scope; a lower-cost worker may prepare a candidate disposition for later acceptance, but cannot bypass the consequence gate by relabeling the acceptance result provisional.

After a sufficiently routed semantic/currentness/authority decision is frozen, an exact deterministic application slice may legitimately use a lower existing profile slice or fresh lower classification when authority, target, preconditions, retention/recovery consequences, and apply-time controls are all resolved. The stronger consequence slice is not sticky.

## Exception and review transitions

When an exception gate fires:

- reclassify only the minimum affected slice unless coupling proves broader escalation necessary;
- preserve unaffected worker mechanics at their lower route;
- do not make stronger reasoning sticky after the gate resolves; and
- follow the profile's return rule.

When a review/calibration slice completes:

- its floor is evidence about that review only;
- later worker execution returns to the profile's base envelope unless new evidence requires otherwise; and
- a stronger reviewer does not retroactively mean all worker output required that same route.

When a worker completes and a controller/acceptance slice remains:

- do not reuse the worker floor by inertia;
- select the controller slice from the current profile when it exists, otherwise classify that next bounded slice;
- apply active-route sufficiency before substantive controller judgment; and
- after controller resolution, follow the capability's current return rule rather than making the controller floor sticky for later workers.

When a consequence gate is reached:

- do not treat the prior worker/preparation floor as evidence for the crossing slice;
- select the already-modeled next slice or freshly classify the consequence-bearing operation;
- apply active-route sufficiency before output becomes governing/current/accepted or the material effect occurs; and
- after the consequence-bearing slice resolves, return to the profile's lower route when the remaining mechanics independently qualify.

## Interaction with active-route sufficiency

A selected profile slice may supply the semantic floor needed by `active-route-sufficiency.md` without fresh full classification.

Typical hot path:

```text
current capability/profile known
    -> identify base slice
    -> recover base portable floor
    -> active-route sufficiency check
    -> sufficient => run worker/preparation
    -> worker accepted + parent completion remains
    -> identify controller/transition slice or classify next slice
    -> active-route sufficiency check again

preparation reaches declared consequence gate
    -> end preparation slice
    -> select existing next profile slice or classify consequence-bearing slice
    -> active-route sufficiency check
    -> crossing allowed only if sufficient and natural-owner authority/acceptance gates also pass
```

Only hydrate classification when the profile is absent, stale, contradicted, current evidence exceeds it, or the next required operation is not modeled by the profile.

## Interaction with continuation / degradation

A continuation/handoff may retain the current capability/profile identity, selected slice, and material consequence-gate state as compact provenance when useful. On resume, `continuity-and-integrity.md` must verify that the same profile/slice/gate remains applicable; it must not freeze an old profile by identity alone.

An in-flight route degradation does not change the selected profile slice unless the semantic work itself changed. A consequence boundary still requires its own fresh sufficiency check even when preparation continued successfully under a degraded-but-sufficient route.

A target payload's completion may terminate only that payload slice. If the owning continuation still requires return interpretation/origin reconciliation or another consequence-bearing controller phase, that phase remains separately routed under its natural owner; payload strength and controller strength must not flatten each other.

## Outputs

Return:

- capability/profile identity;
- selected slice: `base | exception | review | transition-controller | other`;
- portable profile floor and material surface requirements;
- fired exception/review/transition evidence when applicable;
- material consequence gate, prepared-output constraint, next slice, and guaranteed control/acceptance owner when applicable;
- transition/completion owner when decomposition makes it material;
- return rule;
- whether fresh classification is required; and
- evolution/dogfood mismatch when material.

## Reverse checks

Verify that:

- profile authority is current;
- worker/exception/review/controller were not flattened;
- a future review/controller/consequence slice did not raise current base work;
- a consequence gate did not become a universal high floor or new slice enum;
- preparation labels were not mistaken for structural non-acceptance isolation;
- current evidence and reachable consequence can still raise the floor;
- provider labels did not enter profile semantics;
- profile mismatch was not silently normalized;
- stronger exception/review/controller/consequence routes remain non-sticky; and
- worker completion did not erase a required transition/completion or consequence owner.
