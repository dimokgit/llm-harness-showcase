---
title: Skill Operational Type — Source of Truth
pip_type: STANDARD
pip_scope: per_task
pip_priority: governing
llf_profile: executable_complex
standard_id: skill_type
version: v1
status: active
last_pip_update: 2026-06-27
purpose: >
  Define the closed primary operational type taxonomy for maintained skills under
  openai/skills so ownership, delegation, and expected terminal behavior are clear.
---

# Skill Operational Type — Source of Truth

## Purpose and scope

This SoT defines the valid primary operational types for skill packages and `SKILL.md` entrypoints under `openai/skills/`.

Related owners remain authoritative:

- `openai/concepts/runbook__sot.md` owns normative compiler-generated runbook conformance;
- `openai/concepts/prompt_instruction_packet__sot.md` owns PIP family membership and shared metadata semantics;
- `openai/concepts/prompt_attachments_types.md` owns the closed `pip_type` taxonomy and operational-job meanings;
- each individual `SKILL.md` owns its declared `skill_type` and task-specific behavior.

## Core rule

A skill classified under this taxonomy has exactly one primary `skill_type`.

```yaml
skill_type: <guidance | workflow | runbook | router | gate | mode | orchestrator>
```

Classify by the skill's dominant owned result, not by incidental verbs, sections, references, or helper calls.

A skill may call or contain behavior associated with other types. That does not change its primary type unless its owned terminal result changes.

## Closed type set

| Type | Dominant owned result | Boundary |
| --- | --- | --- |
| `guidance` | Bounded judgment criteria, heuristics, or interpretation | Does not require a procedural terminal result. |
| `workflow` | An ordered or conditional task procedure that produces a task result | Does not claim normative compiler-generated `RUNBOOK` conformance. |
| `runbook` | One bounded operational job executed by a conforming `RUNBOOK` derivative | Requires the authority, result, acceptance, escalation, and traceability contract owned by `runbook__sot.md`. |
| `router` | Selection of the correct owner, destination, lens, skill, or operating mode | Delegates after selection and does not absorb downstream execution. |
| `gate` | An allow, block, downgrade, defer, or escalate decision with visible reasons | Ends at the decision or receipt unless a separate workflow owns what follows. |
| `mode` | A sustained change to communication or operating posture while active | Persists until its own deactivation condition; it is not a task procedure. |
| `orchestrator` | Coordinated lifecycle progress across multiple units, owners, gates, routes, or artifacts | Owns cross-step state and continuation, but not subordinate doctrine. |

## Classification procedure

Determine the skill's dominant owned result before assigning a type.

If two rules remain equally primary, the skill boundary is unresolved. Split the responsibilities or identify the single result the skill owns before assigning a type.

When one dominant result is resolved, apply the matching rule:

1. If the dominant result is a sustained operating posture, classify `mode`.
2. If the dominant result is lifecycle progress coordinated across multiple units or owners, classify `orchestrator`.
3. If the dominant result is a destination or owner selection, classify `router`.
4. If the dominant result is an admissibility, readiness, acceptance, or continuation decision, classify `gate`.
5. If the dominant result is execution of a compiler-generated bounded operational derivative conforming to `runbook__sot.md`, classify `runbook`.
6. If the dominant result is an ordered or conditional task procedure without normative runbook status, classify `workflow`.
7. If the dominant result only shapes bounded judgment, classify `guidance`.

## Metadata and traits

When declared, `skill_type` is singular. Do not encode hybrid ownership as a list of types.

Optional `skill_traits` may describe secondary properties without changing ownership:

```yaml
skill_type: orchestrator
skill_traits:
  - stateful
  - artifact_maintaining
  - routes_to_subskills
```

Traits are descriptive only. They do not grant authority, alter dispatch, or replace the primary type.

## Relationship to `pip_type`

`skill_type` and `pip_type` are separate dimensions:

- `skill_type` — what dominant operational result does this skill own? This SoT owns that taxonomy.
- `pip_type` — what primary operational job does this assistant-operational artifact perform inside the PIP family? `openai/concepts/prompt_attachments_types.md` owns that taxonomy; `openai/concepts/prompt_instruction_packet__sot.md` owns family membership and shared metadata.

A conforming skill runbook may therefore declare both:

```yaml
skill_type: runbook
pip_type: RUNBOOK
```

Do not use `skill_type: runbook` to bypass `runbook__sot.md` conformance.

## Acceptance checks

A declared skill classification is valid when:

- exactly one primary type is declared;
- the type belongs to the closed set in this SoT;
- the type matches the skill's owned terminal result;
- router, gate, and orchestrator boundaries remain distinct;
- `workflow` is not mislabeled as normative `runbook`;
- optional traits do not carry ownership;
- the classification does not duplicate or override task-specific skill doctrine.
