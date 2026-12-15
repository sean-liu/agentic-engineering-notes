# Reasoning Strength Routing

A provider-neutral Agent Skill for choosing a sufficient **model, native reasoning control, and execution target** for a bounded task. It separates capability demand from deliberation and assurance, then compares candidates using current evidence rather than a fixed model ranking.

**Semantic version:** 0.23.5 · **Public projection:** 1 · **Package:** `0.23.5+public.1`

**Author and maintainer:** Sean Liu · [Public source](https://github.com/sean-liu/agentic-engineering-notes/tree/main/skills/reasoning-strength-routing)

This is an instruction package, not an inference service, benchmark, automatic provider switcher, or enforceable security boundary. Its usefulness depends on the consuming model, supplied evidence, available tools, and the host's actual controls.

## What it does

RSR first bounds the work and its reachable consequences. It classifies capability (`C1`–`C4`) separately from deliberation/assurance (`R1`–`R4`), preserving material refinements rather than translating a task name directly into a model tier. These are qualitative requirements, not measured model scores or universal effort equivalents.

It then qualifies candidate observations for the exact target, compares only sufficiently evidenced candidates, and recommends the least total-cost sufficient option within that comparison. Cost includes relevant verification, supervision, switching and repair overhead—not just a nominal price. Unknown cost is not zero, and a stronger-sounding model name is not evidence of sufficiency.

With sufficient current supplied observations, a concrete recommendation is possible offline. Without them, the useful result is a requirements envelope, conditional comparison, and the exact missing facts. A recommendation does not establish account entitlement, the active setting, a completed switch, or permission to execute the underlying task.

## Start here

Clone this repository and check the package using Python 3.10 or later:

```sh
git clone https://github.com/sean-liu/agentic-engineering-notes.git
cd agentic-engineering-notes
python3 skills/reasoning-strength-routing/validate_package.py
```

Keep the entire directory. The six required runtime members are:

| Member | Role |
| --- | --- |
| [SKILL.md](SKILL.md) | Entry point, decision kernel and standalone fallback |
| [classification-and-joint-selection.md](references/classification-and-joint-selection.md) | Portable capability, assurance and eligibility |
| [operating-route-profiles.md](references/operating-route-profiles.md) | Optional capability-owned decomposition |
| [active-route-sufficiency.md](references/active-route-sufficiency.md) | Compare the next slice with the observed or confirmed route |
| [continuity-and-integrity.md](references/continuity-and-integrity.md) | Preserve requirements across continuation and route changes |
| [runtime-projection-and-capacity.md](references/runtime-projection-and-capacity.md) | Candidate evidence, mapping and optional capacity forecasts |

For an agent with filesystem access, give it the exact package path and ask it to read `SKILL.md`, then the components needed for your request. All six members must remain available even when only some are read for a particular operation. Do not replace the directory with the front door alone.

For an ordinary chat, attach all six runtime files and explicitly ask the model to use them. Confirm that the host can actually read the attachments; supplying files is not proof that they were consumed or that a native Skill was installed. This release does not verify a particular provider's native installation interface.

A minimal request is:

> Use the attached complete Reasoning Strength Routing package. Recommend a route for the bounded task below, using only the supplied candidate observations. State the target, model and native control; explain material uncertainty and the next reassessment boundary. Do not change settings or execute the task. Treat every example observation as synthetic, not a claim about a real provider.

Supply the task, consequence boundary, exact target, and observations covering candidate identity/generation, native controls, applicability, availability, task-relevant capability, and relevant cost/constraints. Natural-language observations are supported; no special adapter or compulsory schema is required. See the [worked examples and eight checks](examples/standalone.md).

## Optional peers are not installation requirements

The runtime text retains abstract interoperability with decision judgment, surface interpretation, predicate composition, usage and continuity owners. They are **not bundled**. For the declared standalone recommendation operation, absent procedural peers default to native-model reasoning, without an extra approval round. Do not fabricate a peer invocation or claim equivalent formal assurance.

A missing file in RSR's own six-file unit is different from a missing optional peer. Genuine missing evidence, permissions, tools and independently required acceptance controls still constrain their dependent result or effect. A known governed environment cannot evade its actual requirements by calling itself standalone. Host and safety instructions remain controlling.

No personal configuration, private repository, companion Skill, API key, network access or usage meter is required for an adequately supplied offline recommendation. A live-provider claim may require current authoritative evidence; the package contains no maintained model catalog. Capacity forecasts are optional and require their own evidence. They are not observed usage or promises of completion.

## Evidence and support boundary

This package is an inspectable routing artifact for users of capable instruction-following models. The following is a **maintainer-reported evidence summary**, not a public independently reproducible benchmark; private receiver transcripts are not distributed.

| Evidence | Supported conclusion | Important limit |
| --- | --- | --- |
| Eight scoped behavioral checks in one ordinary ChatGPT conversation, assessed against fixed predicates | Useful missing-evidence advice; concrete supplied-evidence selection; recommendation/effect separation; stale, conflicting and wrong-target handling; fixed controls; documentation-only control qualification | Shared conversation and disclosed prior account-memory contamination; not clean-host isolation. Effective effort was not independently observed. |
| Separate strict Qwen 7B receiver run: 3 PASS, 17 FAIL, 2 UNVERIFIED across 22 RSR cases | Negative evidence against a universal instruction-adherence claim | Different test conditions and cases; not a comparative success rate or a causal model-capability finding. Compatibility is not established. |
| Dated Claude documentation input used in a controlled advice case | Documentation-qualified advice can preserve native-control distinctions | No live Claude execution, account entitlement, or provider switch was tested. |
| No live Kimi or provider-switching result in the initial evaluation | No such support claim | Documentation portability is not native-host or cross-provider execution proof. |
| Package hashes, member/link checks and disclosure review | Integrity and closure of the reviewed public files | Static checks do not establish model adherence, security enforcement or routing quality. |

Version `0.23.5+public.1` adds a [worked example of a combined interface](examples/standalone.md#one-interface-two-executors). It shows how to recommend a route when the same conversation can use a hosted editor or a separate local runner. The six runtime files retain the behavior of `0.23.4+public.1`. Only the version marker changed. The behavioral results above come from earlier runs.

The public edition omits five private link targets and generalizes deployment paths and trace identifiers. It preserves the peer names, conditional rules and standalone fallback. Three runtime files carry projection notices. The other three match their source byte for byte.

There is no claim of measured savings, globally optimal routing, hidden model-substitution detection, universal compatibility, live provider validation, or autonomous switching. Recheck actual provider facts and validate behavior for your own use before consequential reliance.

## Validation and reproducibility

[manifest.json](manifest.json) records SHA-256 digests and byte sizes for the eleven non-manifest package files. The manifest intentionally does not hash itself; Git commit identity provides the outer version boundary. Pin an immutable public commit when reproducing a release.

[validate_package.py](validate_package.py) checks exact file membership, hashes, six-member closure, version/frontmatter markers, local Markdown links and heading anchors, and the standard license digest. It reads only this directory and performs no network operation or installation. Success reports **package integrity**, not a behavioral PASS. The manifest is a consistency check, not a signature or an independent trust root.

For behavioral evaluation, run the eight cases in [examples/standalone.md](examples/standalone.md) on your intended host. Freeze the first outputs; record supplied files, actual reads, model/control evidence, context contamination, unavailable tools and deviations. Compare outputs with the stated predicates without rewriting failures. Do not reinterpret these synthetic cases as real product claims or claim an independent test from an already familiar authoring session.

## License and attribution

Copyright 2026 Sean Liu. This directory and its included files are licensed under the complete, unmodified [Apache License 2.0](LICENSE); retain the accompanying [NOTICE](NOTICE) and applicable notices when redistributing as required by the license. The license's actual terms, including its scoped patent grant, govern. No patent clearance, trademark right, endorsement, or additional mandatory public-credit requirement is asserted.

This package-local license does **not** relicense repository articles, unrelated material, or unpublished work. A voluntary acknowledgment of Reasoning Strength Routing and a link to its public source are welcome; they are not additional license conditions.
