---
title: "Beyond Task Difficulty: Routing Reasoning in Agentic Systems"
published_at: 2026-12-20
platform: LinkedIn
status: published
source_url: https://www.linkedin.com/pulse/beyond-task-difficulty-routing-reasoning-agentic-systems-yixiong-liu-j0xfc
---

# Beyond Task Difficulty: Routing Reasoning in Agentic Systems

*Text edition of the [original illustrated LinkedIn article](https://www.linkedin.com/pulse/beyond-task-difficulty-routing-reasoning-agentic-systems-yixiong-liu-j0xfc). The explanatory figures are represented by their captions and surrounding text.*

Consider two agents asked to refund $50 to the customer on order 1842. Both start with the same order data and need to identify the correct recipient and amount. The first can only prepare a refund request. A separate approval service checks the order, recipient, amount and authorization before allowing payment. The agent cannot bypass that service, and its draft cannot be treated as approval on its own. The second agent can submit the refund directly, without that independent check.

Now suppose both select the wrong recipient. In the first setup, the approval service can catch the error before payment. In the second, the money may go to the wrong person. Identifying the correct recipient takes the same reasoning in both cases, but the second mistake can travel further.

This is a hypothetical example, not a real incident. Task difficulty alone cannot tell us which model or reasoning setting is sufficient. We also need to know what the agent can affect, which checks can stop a mistake, and where the work will run. By reasoning routing, I mean choosing the model, the reasoning setting it offers, and the execution environment for a particular step.

## Can the model do the job? What if it gets it wrong?

Suppose the refund is less straightforward. The agent needs to combine the original order, previous partial refunds and exceptions in the refund policy. If the model cannot work through those records, rejecting its incorrect requests does not make it capable of producing a correct one. A validator may prevent an incorrect payment, but we still need a model that can do the work.

Even a capable model can select the wrong recipient or miss an exception. That leaves two questions. First, can the model do the work? That is capability. Second, how carefully must it reason, and what checks or evidence are needed before we rely on its output? That covers deliberation and assurance.

More reasoning cannot supply missing order records, grant refund permission, or replace an authorized decision about whether the customer is entitled to a refund.

## Look at the current step, not just the workflow

A refund workflow might have three stages: prepare a request, review and approve it, then execute the approved payment. A lower-cost route may be enough to prepare the draft if it can do the work correctly and no one can act on the draft before an adequate check. Reviewing a disputed policy exception may call for deeper reasoning or a more capable model. Once the exact refund request has been approved, submitting it may be a mechanical step that needs no further model judgment.

Making a payment has serious consequences, but it does not necessarily require the most powerful model if the exact request has already been authorized. The system must still check that the approved request is applied to the correct target, that the authorization remains valid, and that its safeguards and recovery measures are adequate. If the recipient changes or the authorization expires, the system needs a fresh check. More reasoning alone cannot fix either problem.

A draft is not automatically harmless either. Imagine that the refund agent has no payment permission, but another service treats its draft as an approval and pays immediately. The agent cannot pay directly, yet its output can still cause a payment. Calling something a draft, promising a later review, or keeping a reversible file change does not prove that the effects of an error are contained.

Focus on the current step. How far can an error travel before it reaches a check or reassessment that is guaranteed to occur and can stop it? I call this the reachable consequence horizon. It is a qualitative judgment, not a numerical risk score. A later payment does not automatically make every earlier step high-risk, and a read-only operation is not automatically low-risk.

## What does the verification actually check?

Back to the refund. A JSON schema can check that the amount is a number and required fields are present. A $50 limit can enforce a maximum amount. Neither tells us whether the customer is entitled to a refund. Checking the recipient against the current order records answers a different question: is the refund going to the right person? Each check is useful for the particular failure it covers.

Imagine two checks detect the same recipient mismatch. One rejects the request before it can be used for payment. The other records a warning but allows submission to continue. Both detect the error; only the first prevents that error from reaching the payment.

*Figure 1. Detecting the error is not the same as stopping the payment. This assumes the rejecting check cannot be bypassed.*

For a check to provide useful assurance, it must use the right, current data and test the exact request that will be executed. It must run before anyone relies on the result. The check cannot be bypassed, and the action must be blocked if a required check fails or cannot run. A check against an outdated order record, a different request, or an incorrect policy might pass while missing the actual error. Anything the agent can affect before the check needs its own safeguards or a recovery path.

Checks can provide some of the assurance a step needs. A lower-cost route may be sufficient if the same requirements are still met. Checking the recipient does not establish refund eligibility. Other safeguards and sufficient model capability are still needed. Repeated invalid requests may erase savings through retries, additional checks and human review.

## Reassess the route when the work changes

Consider a [different engineering scenario](https://github.com/sean-liu/agentic-engineering-notes/blob/7b84db85e4cc3f7971bed6f2a2293f98d9e85b25/skills/reasoning-strength-routing/examples/standalone.md#one-interface-two-executors): an agent is asked to review a code change for interactions between two modules, then run the repository’s tests. The agent can see the uploaded patch in a hosted editor. Running tests requires a separate local runner, and we have not confirmed access to it. Assume evidence from comparable reviews supports one model at High. Another model missed important interactions, and a third has not shown an advantage for this review.

The agent can recommend the supported route and complete the review. The tests must wait until we confirm access to the local runner, the correct working copy and revision, and permission to run them. A more powerful model in the hosted editor cannot make the missing repository available. If High is no longer available for the recommended model, we need to reconsider the review route too. These are two different problems, even if they happen in the same conversation.

This is why I choose the model, its available reasoning setting, and where the work actually runs together. Some models offer several reasoning settings, while others offer no separate setting at all. A model available in one environment may not be available in another, and evidence from one environment may not apply to the other. If I do not have enough information, I would rather make a conditional recommendation and say what is missing than name a model I cannot verify.

Before comparing costs, verify that a route has the capability, safeguards, access and permission needed for the step. If the available evidence leaves a requirement unresolved, keep that route unverified. Compare total cost among the verified sufficient routes. Count not only model calls, but also checks, human supervision, switching overhead, rebuilding context and likely rework. The current route may still be the best choice. Reconsider it when something meaningful changes, and keep it when it remains sufficient and cost-effective. Recommending a switch does not mean one has happened.

## How RSR chooses a route

I built Reasoning Strength Routing (RSR) to make these decisions explicit and reusable. The [public instruction package, version 0.23.5+public.1](https://github.com/sean-liu/agentic-engineering-notes/blob/7b84db85e4cc3f7971bed6f2a2293f98d9e85b25/skills/reasoning-strength-routing/README.md), sets out how to judge what a model must be capable of, how carefully it needs to reason, what safeguards are required, and how far a mistake can travel. It then compares the model, reasoning setting and execution environment using current evidence. RSR recommends a route. It does not run models, switch them automatically or enforce security controls.

Consider a fictional example adapted from the public package. An agent must find contradictions across three technical contracts without editing files. One contract might say a request expires ten minutes after approval, while another permits submission of that same request up to thirty minutes after approval. Finding typos is not enough. Evidence from comparable reviews at the proposed setting is more useful than a general accuracy score. The candidates below share an execution environment; their relative total costs and sufficiency are assumed, not measured.

Model A at High costs 1 but does not meet the requirements. Model B at High costs 3 and is sufficient on the supplied evidence. Evidence for B at High does not establish that B is sufficient at Medium, so that setting remains unverified. Model C at Max costs 8 and is also sufficient.

*Figure 2. Fictional candidates, same task and environment. Costs and sufficiency are assumed, not measured. Adapted from the [standalone examples](https://github.com/sean-liu/agentic-engineering-notes/blob/7b84db85e4cc3f7971bed6f2a2293f98d9e85b25/skills/reasoning-strength-routing/examples/standalone.md) (see instructions there); Model C uses Max here.*

Given these assumptions, RSR recommends Model B at High. It meets the requirements at a lower cost than C. A costs less but is not good enough for the task. Now change one condition: two equally authoritative, current sources disagree about whether B is available. Until that conflict is resolved, we cannot count B as a verified option. Model C at Max becomes the remaining sufficient choice. This is a recommendation based on the supplied options, not a claim of global optimality or evidence that any setting has actually changed.

A short policy that takes risk and controls into account might make the same choices. I have not established that RSR performs better than such a policy. What the package offers is a set of decision rules and examples that others can inspect and challenge.

The [published evidence summary](https://github.com/sean-liu/agentic-engineering-notes/blob/7b84db85e4cc3f7971bed6f2a2293f98d9e85b25/skills/reasoning-strength-routing/README.md#evidence-and-support-boundary) reports eight behavioral checks from an earlier run in one ChatGPT conversation, rather than new tests of the current release. Those checks shared context and were affected by prior account memory, so they were not independent. They mainly tested how RSR selects between options using supplied evidence, handles missing or conflicting information, and distinguishes a recommendation from an action. They did not independently establish that RSR can correctly judge the consequences of an error.

A separate strict Qwen 7B run recorded 3 passes, 17 failures and 2 unverified cases. The public summary does not break down the causes of those failures. The test cases and conditions differed, so the numbers cannot be used to rank the models. Static package checks verify file integrity and completeness, not the quality of routing decisions. The evidence does not establish that RSR works across all environments, that any model switch occurred, or that using RSR saves money.

*To reproduce the published checks, use all six required runtime files and the original inputs. Compare the first response with the expected conditions before correcting it.*

The part I would like other engineers to challenge is the decision itself. Take a step in one of your agent workflows and change a single condition: remove a blocking control, let a draft become authoritative, or move the work to an execution environment that lacks a required tool. Does the route you would choose change? If it does, task difficulty alone was not enough to describe the decision.
