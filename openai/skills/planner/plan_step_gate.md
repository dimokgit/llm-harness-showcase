---
artifact_role: planner_plan_step_gate
owner_skill: openai/skills/planner/SKILL.md
status: active
source_reference: openai/concepts/planner_work_unit_lifecycle__sot.md
---

# Planner Plan-Step Gate

## Purpose

Judge whether one existing or proposed plan-level step is the smallest coherent work unit justified by the plan's current objective and current evidence.

## Authority boundary

`openai/concepts/planner_work_unit_lifecycle__sot.md` owns planner work-unit meaning, progressive decomposition, lifecycle stages, completion, and loopback semantics.

This document owns the plan-step criteria, disposition vocabulary, and Planner-facing admissibility result.

Caller ownership remains separate:

- Scope incorporates these criteria as subject-matter guidance for `\SCOPE \STEP` and owns the resulting analysis, validation, disposition, and report;
- Planner owns candidate derivation for ordinary `PREDEFINED`, `plan`, `create`, `maintain`, and `handoff` plan-level mutations and applies this gate before persisting a proposed plan-level step;
- Agile Plan Mode owns Agile candidate derivation and one-work-unit cardinality;
- Spawn Gate owns same-lifecycle versus independent-lifecycle classification and returns plan-level candidates to Planner without bypassing this gate;
- Planner owns plan/task mutation authorization, whole-container reconciliation, and durable state.

## Use when

Use this document when:

- `\SCOPE \STEP` needs plan-step subject-matter criteria to audit an existing plan-level step;
- any Planner corridor applies this gate to a proposed plan-level step, regardless of `AGILE | PREDEFINED` mode or whether it is an initial or later step.

Task-local steps are outside this gate's automatic creation scope and remain governed by task-local lifecycle decomposition.

## Required inputs

Read the complete current plan, or the complete proposed plan context before a new plan exists, and resolve:

- the plan's current objective and settled invariants;
- the target existing or proposed plan-level step;
- every concurrently proposed plan-level step in the same candidate mutation;
- prior completed or terminal work-unit outcomes, or `none` for an initial step;
- cumulative findings and evidence;
- the unresolved need that remains now;
- any other current or concurrently proposed plan-level work unit that could already own the proposed work.

## Judgment procedure

Apply the executable lifecycle checks from `openai/skills/planner/SKILL.md` and the current plan evidence before this corridor; the SoT remains the source of doctrine, not a routine full-document input to this gate:

```text
if a required source or material input is missing or conflicting:
    return BLOCKED, not_reached

if the objective is already satisfied
or no unresolved need remains:
    disposition = CANCEL

else if current evidence invalidates a governing premise
or requires return to an earlier lifecycle stage or work unit:
    disposition = LOOP BACK

else if another current or concurrently proposed plan-level work unit already owns the same need
and completing the target would not produce a useful result independently of that unit:
    disposition = MERGE

else if the target's subject or boundary does not address
the unresolved need, but a different evidence-supported unit does:
    disposition = REPLACE

else if the target addresses the unresolved need
but includes unsupported scope, multiple independent needs,
or speculative implementation machinery:
    disposition = REDUCE

else if the target is one coherent, independently reviewable unit,
contains only evidence-supported work,
and is the smallest unit that can advance the objective:
    disposition = RETAIN

else:
    return BLOCKED, not_reached

return PASS, disposition
```

## Disposition meaning

- `RETAIN` — keep or create the step as written.
- `REDUCE` — preserve the step's supported subject but remove unsupported or independently separable scope.
- `REPLACE` — substitute a different evidence-supported work unit because the target addresses the wrong need or boundary.
- `MERGE` — place the work inside a named other current or concurrently proposed plan-level unit that already owns the same need.
- `CANCEL` — create or retain no step because no unresolved need justifies it.
- `LOOP BACK` — return to the exact earlier stage or work unit required by the new evidence before deciding another step.

A proposed plan-level step must receive `RETAIN` before Planner persists it. Planner may revise an unpersisted candidate from the exact correction and apply this gate again without persisting the proposed step.

When several plan-level steps are proposed in one mutation, evaluate every candidate against the complete proposed plan and the complete candidate set. Planner persists none of those steps until every candidate has a matching `RETAIN` result.

## Returned result

```text
Gate result: PASS | BLOCKED
Disposition: RETAIN | REDUCE | REPLACE | MERGE | CANCEL | LOOP BACK | not_reached
Governing evidence: <objective, terminal outcomes, cumulative findings, and unresolved need>
Smallest justified work unit: <exact unit or none>
Exact correction: <required change, merge target, loopback target, or none>
Planner-state mutation authorization: none
Traceability: openai/skills/planner/plan_step_gate.md
```

`PASS` means the evidence supports a disposition. It does not authorize plan mutation. Scope may use this result shape for its own `\SCOPE \STEP` report without invoking a separate gate workflow.

## Failure guard

Stop if the Planner runtime checks, candidate plan, or material judgment evidence are missing, unreadable, or conflicting. Report the exact gap; do not infer a replacement lifecycle rule. A change to lifecycle doctrine requires separate source-to-consumer impact review, not a full SoT reload on every step judgment.
