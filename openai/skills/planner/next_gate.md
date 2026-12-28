---
artifact_role: planner_next_gate
owner_skill: openai/skills/planner/SKILL.md
status: active
---

# Planner Next Gate

## Purpose

Define how `\PLAN \NEXT` audits the next planner-valid action and how
`\PLAN \NEXT \SELECT` persists one valid step selection in an active plan or task container.

This file is the detailed next-mode procedure for `openai/skills/planner/SKILL.md`. The main `SKILL.md` remains the Planner entrypoint and mode router.

## Use When

Use this gate when one of these is true:

- the user invokes `\PLAN \NEXT`;
- the user invokes `\PLAN \NEXT \SELECT`;
- the user asks what the next planner-valid action is;
- the assistant is about to propose implementation, staging, commit, or close work from an active container;
- the active container has a named next executable step that may cross lifecycle boundaries.

## Invocation Modes

### Audit mode

```text
\PLAN \NEXT [<lane-or-container>]
```

Evaluate dependencies, blockers, Stage validity, Spawn Gate classification, and the single candidate that Next Gate would select. Do not mutate planner artifacts.

### Select mode

```text
\PLAN \NEXT \SELECT [<lane-or-container>]
```

Run the same checks and authorize only these planner-state mutations:

- consume finalized dependency edges through `dependency_reconciliation.md`;
- persist at most one gate-selected step transition from `next | ready` to `active`;
- refresh the containing task or plan state needed to report that selection truthfully.

`\SELECT` authorizes only the bounded Planner-state mutations above; implementation and other mutations require their own authority.

## Core Doctrine

Answer from the active planner graph before local technical intuition.

Container identity, step selection order, Stage/State transitions, dependencies, loopbacks, projected focus, and the universal receipt are governed by `openai/concepts/planner_work_unit_lifecycle__sot.md`.

When no step is active and exactly one gate-valid step already has `State: next`, audit mode exposes that step as projected focus with its durable Stage and `State: next`. Select mode remains the explicit selection-only path for `next | ready -> active`; authorized work may activate that unique eligible step under Planner's executable lifecycle checks without a separate `\SELECT` invocation.

A dependency-constrained, blocked, stale-artifact, close-ready, or spawn-worthy lane routes to that obligation before ordinary implementation work.

## Procedure

1. Identify the exact active plan or task container.
2. Read the relevant container, contained steps, and linked plan-owned state before proposing technical work.
3. When stale or contradictory durable plan state may indicate that the container's operative premise is obsolete, return control to Planner with this exact container path and the triggering evidence so Planner runs Relevance Preflight before dependency reconciliation, artifact refresh, or step selection.
4. Reconcile dependencies before selection:
   - in audit mode, evaluate the live edges using the finalized-edge rules from `openai/skills/planner/dependency_reconciliation.md` without writing;
   - in select mode, run `openai/skills/planner/dependency_reconciliation.md` on the selection container, then reread that container.
5. If one contained step is already `State: active`, use it as current focus. Otherwise identify at most one provisional candidate in this order:
   1. required blocker resolution or Stage loopback;
   2. required validation or final review;
   3. `next` candidates;
   4. ordinary `ready` candidates;
   5. container-level close obligation when no step is selected.
6. If no step is selectable, return the exact container path with no selected focus and route only the applicable container-level obligation.
7. Keep the candidate provisional until every continuation check below passes; its durable State remains unchanged during audit.
8. A commit, staging, missing-artifact, or dirty-index blocker becomes the selected blocker-resolution action.
9. Missing or stale focused validation becomes the selected validation action.
10. Stage validity determines the candidate's current lifecycle action; evidence that requires a loopback selects the appropriate earlier Stage.
11. Spawn Gate classification determines whether the candidate remains in this container or routes to spawn planning.
12. In audit mode, retain an active step as current focus. Otherwise report exactly one surviving candidate already in `State: next` as projected focus with no mutation; a `ready` candidate is reported as the next action but is not projected.
13. In select mode, after steps 8 through 11 pass, reread the selection container and linked plan-owned state. If the same candidate remains uniquely valid, persist at most one `next | ready -> active` transition, refresh only the durable planner-state wording required by that selection, reread the complete affected container, and report the durable post-update state. A changed candidate or blocker returns the observed active, projected-`next`, or none focus with no selection mutation.
14. After dependency reconciliation, blocker checks, validation checks, artifact-state checks, Stage validity, Spawn Gate classification, and any authorized selection mutation are resolved, the answer may name the technical implementation action.

## Non-Actions

- Do not patch code.
- Do not stage or commit.
- Do not infer the next action from local code dependencies before reconciling canonical `Depends on` edges and step State.
- Do not use `Related plans`, plan-creation history, historical continuity prose, or relationship labels as operational release signals.
- Do not report a selected step as implementable when Spawn Gate classification requires a separate plan.
- Do not emit container Stage or a synthetic container ID.
- Do not treat `\SELECT` as authorization for implementation or any mutation outside the bounded Next Gate planner-state change set.

## Required Output

Report:

- exact current container path and linked planner-state paths when applicable;
- invocation mode: `audit` or `select`;
- dependency-reconciliation result and unresolved canonical `Depends on` edges;
- active or projected focus and any required transition in audit mode, or durable post-update focus with its resulting Stage and State in select mode;
- planner-state mutation result: `not authorized`, `applied`, `not needed`, or exact blocker;
- current blocker or `none`;
- required loopback or Stage transition when applicable;
- blocking obligations considered: unresolved dependencies, validation, commit/index, stale artifacts, Relevance Gate routing, and Spawn Gate classification;
- selected next planner action and one-sentence reason;
- any step State or Stage transition required before execution;
- rejected next-action candidates only when they prevent a likely phase mistake.

Return to Planner:

- in audit mode, the durable active step; otherwise one unique surviving `next` step as projected focus; otherwise no selected focus;
- in select mode, the post-update active step when selection succeeds, or the observed active, projected-`next`, or no selected focus when it does not;
- the exact current container path and focus Stage/State evidence needed for Planner's universal receipt.

Planner uses the returned evidence or reconciled state, resolves current focus, and emits the single universal receipt under `openai/skills/planner/SKILL.md`. This gate does not emit a separate Planner receipt.

## Reference Pointers

- Plan-context relevance auditing lives in `openai/skills/planner/relevance_gate.md`.
- Spawn classification details live in `openai/skills/planner/spawn_gate.md`.

Output *this* file name to the chat
