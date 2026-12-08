# Reasoning Selection — Continuity and Route Integrity

At component entry, inherit the [parent early-decision boundary](../SKILL.md#early-decision-participation): frame substantive choices with CDJ before choosing; complete coverage before independent reliance. Same-envelope provisional contributions and completed current reuse avoid recursion. Settled mechanics remain direct.

**Parent:** `reasoning-strength-routing`  
**Component:** `reasoning-strength-routing:continuity-and-integrity`

Use this component when substantially the same bounded work resumes across a conversation/session/runtime/executor/surface boundary, or when reliable evidence shows that the active route changed while the same slice is still underway. It preserves the semantic floor and material consequence-boundary state across route drift/degradation without freezing provider settings or inventing hidden telemetry.

It does not own continuation identity/storage, provider capacity, semantic currentness/acceptance policy, correction semantics, or the target capability's substantive work.

## Distinguish two failure modes

### Continuation route drift

The semantic work is substantially the same, but execution context changed enough that prior active model/effort/surface cannot be assumed.

Typical boundaries:

- new conversation/session/thread;
- terminal/client/executor/delegated-worker/runtime change;
- exact execution-surface or target projection/control change;
- provider/user resting default may have been re-applied;
- active-route observability was lost/stale; or
- user explicitly reports a model/effort/surface change.

### In-flight route degradation

The same bounded slice is still active and reliable evidence indicates provider/runtime interruption, fallback, replacement, or loss of the selected route/capacity.

Do not collapse these cases. Continuation drift asks whether an old floor still applies after context change; in-flight degradation keeps the existing floor unless the work itself changed.

A consequence boundary may occur at either kind of transition. Preserve whether prepared output is still structurally non-current/non-accepted and whether the consequence boundary has or has not been crossed; do not infer crossing from persistence, provider return, or a route change alone.

## Continuation route recovery

At a material continuation boundary:

1. recover continuation identity from trustworthy current context or the owning Continuation/Follow-up/task/handoff artifact; do not manufacture continuity from topic similarity, generic memory, repository name, or an old provider label;
2. recover the last still-applicable semantic route requirement when available: phase, `C*`, `R*`, assurance floor, material surface requirements, and capability/profile slice;
3. when material, recover compact consequence-boundary state: preparation identity, structural non-current/non-accepted constraint, crossing truth, next consequence-bearing slice/floor provenance, guaranteed blocking control/acceptance owner, and mutable source/currentness assumptions;
4. treat prior model/effort/surface mapping only as historical/runtime evidence;
5. reclassify when task meaning, phase, evidence, risk, validation reach, consequence reach, or surface requirement materially changed;
6. compare the still-applicable floor with newly observable/user-confirmed active route;
7. when active route is unknown, compare against the current resting baseline plus explicit current confirmation;
8. if sufficient, continue silently within the currently recovered slice;
9. if a consequence boundary remains ahead, revalidate mutable authority/evidence/preconditions and run active-route sufficiency for the consequence-bearing slice before crossing; and
10. if the floor materially exceeds the baseline or required surface is no longer guaranteed, request the smallest route/surface reconfirmation before substantive continuation, without repeating the reminder until another material boundary occurs.

If no trustworthy prior semantic floor can be recovered, return to fresh classification instead of guessing. If crossing truth or prepared-output currentness is materially ambiguous, preserve the preparation as non-accepted/unresolved and fail closed on the consequence crossing until the natural owner/current state is recovered.

## Storage boundary

Do not create a generic routing database. When losing a material route floor or consequence boundary across a handoff could affect quality/cost/assurance, preserve only the compact envelope inside the natural owner of continuity:

- Follow-up or Controller/member durable work topology when used;
- task/work item;
- repository-delivery handoff;
- Project/domain continuation artifact; or
- another current owner-native mechanism.

Material compact consequence state may include only what later recovery needs: preparation identity, non-current/non-accepted status, consequence boundary not-yet-crossed or exact crossing truth, next-slice floor/provenance, guaranteed control/acceptance owner, and source/currentness assumptions. This Skill interprets the envelope; it does not own continuation storage, durable lifecycle state, acceptance, correction, or retirement.

## Reliable in-flight degradation evidence

Usable evidence includes:

- provider/runtime explicitly reports selected model/effort/surface/capacity changed or became unavailable;
- active executor directly observes a replacement route different from the confirmed route;
- controlling user/orchestrator explicitly reports the displayed route changed/fell back; or
- a governed execution mechanism returns an interruption/fallback state identifying route loss/change.

Weak signals alone are insufficient:

- faster output;
- shorter answer;
- tone/style shift;
- generation pause;
- subjective quality change.

Such signals may justify uncertainty, not an assertion that a specific fallback occurred. If interruption happened and active state is now unknown, treat the next substantive step as a route-observability/continuation boundary.

## Handle in-flight degradation

When reliable evidence establishes a material route change:

1. keep the current slice's still-applicable `C*`, `R*`, assurance and surface floor unchanged unless the work itself changed;
2. compare the replacement/remaining route with that floor before new substantive judgment;
3. if still sufficient, continue quietly unless the change is material to provenance/cost/acceptance;
4. if lower but bounded deterministic/independent compensation still meets the floor, proceed only as `acceptable-lower-route` and retain the exact compensator;
5. if under-strength, stop at the nearest safe boundary before new substantive inference or before a due consequence boundary can be crossed;
6. preserve already-completed work proportionately as provisional/preparatory continuation state rather than discarding it automatically or promoting it to accepted truth;
7. choose `serialize`, `reroute`, `defer`, or `blocked` through `runtime-projection-and-capacity.md` according to current availability;
8. surface one concise notice: selected route is no longer reliably available/sufficient, minimum route needed, and whether prepared work can resume from the checkpoint; and
9. resume only after route is again observed/user-confirmed sufficient or a compensated lower route independently meets the floor.

A degradation **during preparation** is judged against the preparation slice's floor. If the replacement still meets that floor, preparation may continue while the future consequence boundary remains closed and will force its own fresh check.

A degradation **before consequence crossing** keeps the gate closed when the next slice is under-strength or materially unknown. Preserve prepared work and reroute/serialize/defer rather than treating persistence or prior worker success as acceptance.

If reliable evidence discovers an under-strength/unknown route **only after a consequence was already crossed**, do not retroactively claim sufficiency and do not rewrite the accepted/effect history to look pre-validated. Freeze further propagation when the natural owner/mechanism permits, preserve the exact crossing/route uncertainty, and return the matter to the natural acceptance/correction/review owner. RSR reports route-integrity truth; it does not itself revoke semantic conclusions, restore pointers, delete effects, or adjudicate correction.

User desire to continue does not make an objectively under-strength route sufficient for assurance-critical or consequence-bearing work.

## Hidden substitution limitation

This contract cannot guarantee detection of a provider-side substitution that exposes no reliable route-change signal. Preserve epistemic uncertainty rather than inventing telemetry.

A selected semantic floor still governs acceptance judgment, but the router can react only to observed, user-reported, or governed mechanism evidence. A hidden substitution discovered after consequence crossing is therefore correction/review evidence, not proof that the crossing had been route-sufficient.

## Capability-profile interaction

A resumed or degraded slice may retain capability/profile identity and slice as provenance. Revalidate that the profile and selected slice remain current. Do not freeze an old profile by identity alone.

When a profile declares a consequence gate, revalidate the gate, prepared-output constraints, next slice, and guaranteed control/acceptance owner before relying on the prior decomposition. A stale profile cannot silently promote prepared output or prove that a boundary remained unreachable.

In-flight degradation does not change a capability profile slice unless the semantic work itself changed. Consequence crossing, however, is a real phase transition and selects/classifies the next slice even when the preparation route stayed stable.

## Outputs

Return only what origin/receiver needs:

- continuation / current-slice identity provenance;
- recovered still-applicable portable floor and profile slice, if any;
- active route evidence / observability state;
- `stable | degraded | suspected | unknown` integrity;
- `sufficient | under-strength | unknown` sufficiency;
- preserved preparation/provisional checkpoint status when material;
- consequence-boundary crossing truth, next slice, and guaranteed control/acceptance owner when material;
- smallest required route change / compensator; and
- next disposition or need for runtime-capacity mapping / natural-owner correction review.

## Reverse checks

Verify that:

- continuity came from a real owning mechanism/current context, not topic similarity;
- semantic floor rather than provider label was preserved;
- task changes caused reclassification instead of blind inheritance;
- prepared output did not become accepted/current merely because it survived a handoff;
- consequence crossing truth was not inferred from persistence, provider return, or route change;
- stale mutable authority/evidence/currentness was revalidated before resumed acceptance/effect;
- weak style/latency signals did not become exact fallback claims;
- in-flight capacity pressure did not lower semantic demand;
- degradation before versus after consequence crossing preserved distinct truth;
- already-completed work was preserved proportionately without relabeling a governing conclusion as preparation;
- routing storage/retirement/correction stayed with the natural continuation/domain owner; and
- reminders/escalation remain one-shot and non-sticky.
