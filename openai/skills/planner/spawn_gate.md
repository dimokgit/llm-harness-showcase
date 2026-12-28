---
artifact_role: planner_spawn_gate
owner_skill: openai/skills/planner/SKILL.md
status: active
---

# Planner Spawn Gate

## Purpose

Define when and how work inside one active plan becomes a separate plan with its own durable lane state.

This file is the detailed spawn-mode procedure for `openai/skills/planner/SKILL.md`. The main `SKILL.md` remains the Planner entrypoint and routing surface.

## Use When

Use this gate when one of these is true:

- the user invokes `\PLAN \SPAWN`;
- the user asks to convert, split, spawn, restart, or extract a task/step into a separate plan;
- a plan task or contained step has grown into its own development cycle;
- a named source step must explicitly wait on a separate plan or one of its contained steps through canonical `Depends on`.

## Terms

Use:

- `source work unit` for the task or step whose scope triggered classification;
- `separate plan` for the independent-lifecycle plan container;
- `Related plans` only as optional reference context;
- a canonical step-local `Depends on` edge as the only operational cross-plan relation, and only for an explicit wait.

Do not assign durable originating/spawned roles or store contingency links, return conditions, or wake-up receipts.

Avoid parent/child/sub-plan/nested-plan terminology; the separate plan is not contained by the source plan.

## Core Doctrine

Container identity, local `STEP-NN` identity, same-lifecycle task boundaries, and canonical dependency references are governed by `openai/concepts/planner_work_unit_lifecycle__sot.md`.

- A task and its local steps stay inside one plan while they share that plan's objective, owner routing, acceptance boundary, and combined validation lifecycle.
- When work gains an independent lifecycle, create a separate plan instead of expanding a nested task chain.
- Creating the separate plan creates no durable relationship role or reciprocal receipt obligation.
- When a source step explicitly waits, record only its canonical `Depends on` target; otherwise create no operational cross-plan relation.

## Spawn Triggers

Trigger a spawn when the work gains an independent lifecycle, demonstrated by one or more of these:

- it needs its own durable plan state;
- it has an independent source-owner or architecture decision that can complete, pause, fail, or be rejected separately;
- it crosses a package or component boundary with independent acceptance or validation;
- it changes assumptions, APIs, dependencies, or execution order that the source step must consume explicitly;
- it needs a separate option-space, implementation, validation, and final-review cycle;
- it can be deferred, rejected, reverted, or replaced without invalidating the containing task;
- keeping it local would force the containing plan to carry another development cycle rather than task-local steps.

Do not spawn merely because:

- a task has many bullets;
- a task has multiple local `STEP-NN` units;
- implementation has multiple mechanical slices;
- several files implement one coherent behavior;
- tests or documentation accompany the same change story;
- work crosses a package boundary but retains one acceptance and validation lifecycle.

## Same-Lifecycle Outcome

When spawn is not required, keep the work in the existing plan or task.

- A proposed new plan-level step remains unpersisted and returns to Planner's Plan Step Gate pre-mutation condition.
- Task-local decomposition may add or refresh task-local steps under `SKILL.md`'s executable lifecycle checks and mutation invariants; Plan Step Gate is not invoked solely because a task-local step is added.
- Do not create a task inside a task.

## Spawn Procedure

1. Classify the proposed work as same-lifecycle work or independent-lifecycle work requiring a separate plan.
2. If the work is same-lifecycle:
   - when a new plan-level step is required, derive it without writing, return it to Planner's Plan Step Gate pre-mutation condition, and stop without mutating the plan;
   - when task-local decomposition is required, add or refresh task-local steps under `SKILL.md`'s executable lifecycle checks and mutation invariants, and stop.
3. For independent-lifecycle work, name the source work unit and identify the smallest coherent separate-plan subject.
4. Decide whether to move, supersede, preserve, or delete any existing task packet as historical context.
5. Route separate-plan creation through Planner's Agile Plan Mode Gate; do not create or refresh the separate plan directly in Spawn Gate.
6. Require the resulting `AGILE | PREDEFINED` creation path to apply Plan Step Gate to every proposed plan-level step before the plan artifact is persisted.
7. After the separate plan exists through that returned state result, add optional `Related plans` paths only when they provide useful context; they create no operational relation.
8. When a named source step must explicitly wait, set it to `State: waiting` and target the smallest durable owner:
   - whole separate plan: `Depends on: <separate-plan-path>`;
   - contained step in the separate plan: `Depends on: <separate-plan-path>#STEP-NN`.
9. Otherwise keep `Depends on: none`; do not create an operational cross-plan relation.
10. Do not copy the source plan's full task list into the separate plan.
11. Do not let the separate plan mutate unrelated source-plan work.
12. Stop after planning/spawn-state updates unless implementation is separately authorized.

## Explicit Wait

Create a cross-plan dependency only when one named source step cannot continue until a durable target in the separate plan finalizes.

Rules:

- target the separate plan path when the whole plan outcome is required;
- target `<repo-relative-plan-path>#STEP-NN` only when one contained step is the smallest durable owner;
- set the unfinished source step to `State: waiting` whenever `Depends on` is non-empty;
- keep `Related plans` optional and context-only;
- use `openai/skills/planner/dependency_reconciliation.md` for finalized-edge summary and release;
- do not create a relationship record, reciprocal role, return condition, or wake-up receipt.

Whole-plan wait:

```text
State: waiting
Depends on: path/to/separate.plan.md
```

Contained-step wait:

```text
State: waiting
Depends on: path/to/separate.plan.md#STEP-02
```

When no explicit wait is intended, use `Depends on: none` and store no operational cross-plan relation.

## Output Requirements In Spawn Mode

When spawn artifacts are created or updated, report:

- source work unit;
- same-lifecycle or independent-lifecycle classification;
- separate plan path when created or refreshed;
- optional `Related plans` context added, or none;
- exact canonical `Depends on` edge added for an explicit wait, or none;
- validation or review performed.

## Non-Actions

- Do not use spawn mode to avoid a simple next patch.
- Do not create a separate plan merely to store brainstorm bullets.
- Do not create a task inside a task; use local steps or spawn according to lifecycle ownership.
- Do not rename an existing plan into a different story when lane meaning changes materially; create a new plan instead.
- Do not preserve a known-wrong active path as the active next step merely because it already exists.
- Do not store originating/spawned roles, contingency links, return conditions, or wake-up receipts.
- Do not treat `Related plans` or historical continuity prose as dependency release.
- Do not use `#PLAN-NN` or `#TASK-NN` as a container target.

Output *this* file name to the chat
