---
artifact_role: planner_relevance_gate
owner_skill: openai/skills/planner/SKILL.md
status: active
---

# Planner Relevance Gate

## Purpose

Define how Planner Relevance audits whether one active plan or task remains a trustworthy reasoning context for its current lane.

This file owns Relevance applicability and audit semantics. `openai/skills/planner/SKILL.md` remains the Planner entrypoint and owns routing into this gate.

## Use When

Use this gate when one of these is true:

- the user invokes `\PLAN \RELEVANCE <repo-relative-container-path>`;
- repeated corrections may have left rejected premises in active planner state;
- the lane objective, governing contract, or accepted mechanism changed materially after the container was created;
- plan wording marked `accepted`, `selected`, `verified`, `required`, or `final` conflicts with current evidence or an explicit user decision;
- a fresh reader could plausibly reproduce a rejected design by following the container.

Use an exact repo-relative plan or task path. Do not infer the target from recent chat.

## Invocation

Direct invocation remains:

```text
\PLAN \RELEVANCE <repo-relative-container-path>
```

Planner may also invoke this gate automatically when a non-command `## Use When` condition is satisfied.

Both entry paths are audit-only. They authorize no plan mutation, successor creation, archival, staging, commit, implementation, or State transition.

## Core Rule

Evaluate the plan against independently reconstructed current reality; never evaluate current reality through the plan.

Treat plan text as claims to audit, not as evidence of its own relevance. Reconstruct the current lane from the strongest available sources outside the target container:

- explicit current user decisions and corrections;
- governing subject/project SoT and active contracts;
- current repository and validation evidence;
- authoritative linked artifacts whose claims are independently supported.

Linked plan/task/note prose that merely repeats the target's assumptions is not independent evidence.

## Material Claim Classification

Classify each material operative assertion using exactly one label:

- `VERIFIED_CURRENT` — supported and still operative;
- `RELEVANT_UNVERIFIED` — potentially relevant but not established;
- `SUPERSEDED` — once relevant but replaced by a later decision;
- `CONTRADICTED` — conflicts with current evidence or an explicit user decision;
- `SPECULATIVE` — proposed without sufficient evidence;
- `IMPLEMENTATION_RESIDUE` — reflects current code shape but not an accepted requirement;
- `HISTORICAL_ONLY` — useful provenance but unsafe as active guidance.

Audit material assertions only: objective, scope, accepted decisions, selected or rejected mechanisms, active steps, blockers, validation claims, and next actions. Do not classify every sentence mechanically.

## Dispositions

Choose exactly one:

### `RETAIN`

The target remains coherent and mostly current. No active or next action depends on a contradicted, superseded, speculative, or historical-only premise.

### `PRUNE`

The core objective and active path remain valid, but a bounded obsolete section can be removed without reconstructing the lane.

### `SUPERSEDE`

The lane remains recognizable, but its operative architecture, premises, or continuation changed materially. A clean successor container should be created from current evidence, and the old target should become non-authoritative history.

### `RESET`

The target's core framing is no longer trustworthy. Reconstruct the lane from verified facts without importing the target's proposed architecture. The target must not remain an active reasoning source.

## Procedure

1. Resolve the exact target as one readable plan or task container.
2. Read the complete target and identify its current objective, operative decisions, active or projected work, blockers, validation claims, and next action.
3. Reconstruct the smallest current lane state independently under the Core Rule.
4. Compare the target against that reconstruction and classify its material operative assertions.
5. Check contamination indicators:
   - rejected premises remain repeated in active sections;
   - competing correction layers coexist without one current truth;
   - speculative claims carry authority labels such as `accepted`, `selected`, `verified`, `required`, or `final`;
   - the objective changed materially from the target's original framing;
   - current or next work depends on an unverified, superseded, contradicted, or speculative premise;
   - implementation detail is treated as domain doctrine;
   - the target is easier to misapply than to follow correctly.
6. Select exactly one disposition.
7. For `RETAIN` or `PRUNE`, identify the exact current context that remains safe and the bounded follow-up action.
8. For `SUPERSEDE` or `RESET`, produce only this proposed successor seed:
   - `Verified facts`;
   - `Explicitly rejected`;
   - `Unresolved`;
   - `Current objective`;
   - `Next smallest unit`;
   - `Non-actions`.
9. Stop gate work and return the audit result to Planner. Do not perform the proposed prune, supersession, reset, or successor creation without separate authorization.

## Hard Rules

- Do not repair a contaminated target by adding more contradiction notes.
- Do not preserve a rejected mechanism as a fallback, temporary path, or implementation detail.
- Do not copy speculative material into a successor merely because it is detailed.
- Do not use labels inside the target as proof that a claim is accepted or verified.
- When current evidence and target text disagree, current evidence wins.
- When several competing versions of the lane coexist, prefer `SUPERSEDE` or `RESET` over incremental commentary.
- A successor seed starts from verified facts, not from a summary of the obsolete container.
- For `SUPERSEDE` or `RESET`, stop Next Gate selection, implementation, handoff, staging, commit, and close work until a clean active context is accepted.

## Required Output

Report:

- exact target container path;
- disposition: `RETAIN | PRUNE | SUPERSEDE | RESET`;
- concrete evidence supporting the disposition;
- material claim classifications, grouped when useful;
- contamination risks, including misleading authority labels and repeated rejected premises;
- safe active context that may still be carried forward;
- required follow-up action and its authorization boundary;
- planner-state mutation result: `not authorized`.

For `SUPERSEDE` or `RESET`, include the proposed successor seed and state explicitly that the target is unsafe as active reasoning context.

Return the unchanged current-container and focus evidence to Planner. Planner resolves current focus and emits the single universal receipt without changing durable state.

## Non-Actions

- Do not mutate the target or linked planner artifacts.
- Do not create, archive, close, rename, move, or delete a plan or task.
- Do not select a step or change Stage, State, or `Depends on`.
- Do not patch code, stage, commit, or begin implementation.
- Do not turn the audit into open-ended architecture discovery.

Traceability: output *this* file name to the chat.
