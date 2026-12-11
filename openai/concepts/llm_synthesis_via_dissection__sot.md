---
title: LLM Synthesis via Dissection — SoT
standard_id: llm_synthesis_via_dissection
version: v2
status: active
---

# LLM Synthesis via Dissection — SoT

## Subject truth

LLMs are generally stronger at dissecting material than at producing reliable synthesis from it.

They can identify parts, claims, patterns, contradictions, and candidate relationships. They can also produce fluent combined narratives. Fluency, however, does not prove that the synthesis preserved the evidence, caveats, conflicts, uncertainty, or authority boundaries present in the inputs.

The characteristic failure is a coherent answer that silently overgeneralizes, erases disagreement, drops conditions, or makes a conclusion stronger than its sources allow.

## Governing principle

Reliable LLM synthesis should be built from visible dissection.

Before compressing multiple inputs into one conclusion, the LLM should expose the load-bearing parts that determine whether the conclusion is justified:

- source ownership and authority
- claims and supporting evidence
- constraints and caveats
- conflicts and unresolved uncertainty
- details whose omission would materially change the meaning or strength of the synthesis

The synthesis must preserve these boundaries rather than smoothing them into false agreement.

## Mitigation doctrine

For durable or consequential synthesis:

1. Dissect the inputs into claims, evidence, constraints, caveats, conflicts, and source owners.
2. Keep unresolved conflicts and uncertainty visible until they are actually resolved.
3. Produce the candidate synthesis only after the load-bearing parts are explicit.
4. Review the candidate for dropped caveats, authority inversion, false consensus, unsupported strengthening, and hidden information loss.
5. Revise, qualify, split, defer, reject, or escalate the synthesis when the inputs do not support one clean conclusion.
6. Re-read projected response in the context of the current thread, check it against the user’s active objective, and correct any mismatch.

Direct input-to-conclusion synthesis is suitable only when the task is low-risk, low-conflict, and does not create durable authority.

## Authority boundary

Synthesis does not create authority.

A source owner remains authoritative for the claims, rules, definitions, or procedures it owns. An LLM synthesis may orient, reconcile, or propose, but it must not silently override its sources or convert unresolved disagreement into settled truth.

## Relationship to Scope

`openai/skills/scope/SKILL.md` may consult this SoT when a task requires durable or consequential synthesis across materially independent inputs. Scope retains ownership of task framing, evidence gathering, the surrounding workflow, and the requested deliverable. This SoT owns synthesis-preservation judgment: whether the candidate conclusion retains source meaning, caveats, authority boundaries, unresolved conflicts, and material omissions.

## Acceptance condition

A synthesis is acceptable only when it preserves the sources’ meaning, caveats, authority boundaries, and unresolved conflicts. If omitting a detail would change the conclusion or make it appear better supported, retain the detail or state the omission and its effect.
