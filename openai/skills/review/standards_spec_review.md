---
artifact_role: review_standards_spec_lens
owner_skill: openai/skills/review/SKILL.md
status: active
---

# Standards vs Spec Review

## Purpose

Evaluate one reviewed change along two independent axes so repository-conformance quality cannot hide requirement-fidelity defects, and requirement fidelity cannot excuse repository-standard violations.

## Standards axis

Use the governing repository, project, component, usage, and coding-standard sources that materially apply to the reviewed change.

- A hard Standards finding requires a concrete governing rule and evidence that the reviewed change violates it; cite the owning source.
- Generic code smells and design heuristics are judgement cues that may prompt inspection, but they do not produce a Standards `FAIL` without a concrete governing rule.
- When a governing local standard explicitly permits or prefers behavior that a generic smell heuristic would question, the local standard controls the Standards result.
- Do not turn tooling-enforced formatting or mechanically rejected states into duplicate review findings unless the requested review specifically needs that evidence.

## Spec axis

Use the concrete source that states the expected behavior for the reviewed change, such as an explicit user requirement, specification, plan/task requirement, issue/PR intent, or equivalent governing request.

Check independently for:

- required behavior that is missing or only partially implemented;
- behavior added beyond the requested scope;
- requested behavior that appears implemented but is materially wrong;
- implementation choices that contradict an explicit requirement even when they otherwise look clean or maintainable.

Do not invent additional requirements from generic best practices. If the required expectation source is missing, unreadable, or materially conflicting, return `BLOCKED` rather than guessing.

## Separation and result

Keep Standards and Spec findings separate through reporting and terminal judgment. One axis does not cancel, rerank, or repair the other.

Report each axis's evidence and outcome separately, retaining proven defects and missing evidence. After evaluating all independently evaluable evidence, aggregate axis results with `BLOCKED > FAIL > PASS`: `BLOCKED` if either axis cannot evaluate material required evidence or an unresolved authoritative conflict prevents deciding correctness; otherwise `FAIL` if either axis proves a material defect; otherwise `PASS` when both pass. Preserve proven defects even when the aggregate result is `BLOCKED`.

## Provenance

This local lens adapts subject doctrine from Matt Pocock's `code-review` skill. See [UPSTREAM.md](UPSTREAM.md) for source provenance and the complete upstream license notice.
