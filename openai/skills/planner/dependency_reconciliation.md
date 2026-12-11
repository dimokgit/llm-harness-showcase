---
artifact_role: planner_dependency_reconciliation
owner_skill: openai/skills/planner/SKILL.md
status: active
source_doctrine: openai/concepts/planner_work_unit_lifecycle__sot.md
---

# Planner Dependency Reconciliation

## Purpose

Reconcile live dependency edges in one explicitly supplied plan or task container.

This file owns dependency-reconciliation mechanics only. `openai/concepts/planner_work_unit_lifecycle__sot.md` owns dependency meaning; `openai/skills/planner/SKILL.md` owns mutation authorization and whole-container reconciliation.

## Use When

Use whenever one exact plan or task container must reconcile its live `Depends on` edges.

## Required Input

Provide:

- one exact repo-relative plan or task path;
- Planner mutation authorization for that container from the active caller corridor;
- zero or more exact canonical dependency edges explicitly overridden by the user;
- repository access sufficient to read the supplied container and referenced live artifacts.

An override must identify both the owning waiting step and the exact target reference. Never infer an override.

## Failure Guards

STOP when:

- the Planner lifecycle runtime checks in `openai/skills/planner/SKILL.md` are missing, unreadable, or inconsistent with this gate;
- Planner mutation authorization for the supplied container is absent;
- the supplied container is missing or unreadable;
- a `Depends on` reference is malformed or ambiguous;
- a referenced artifact exists but cannot be read;
- the owning step violates the required `State: waiting` and nonempty `Depends on` coupling in Planner's runtime checks.

The exact target is absent when the referenced artifact does not exist or the readable artifact does not contain the exact stable ID. Target absence finalizes that edge; it is not a read failure.

## Finalized Edge

One live dependency edge is finalized when at least one condition applies:

- the exact target does not exist;
- the target is a step with `State: completed | cancelled`;
- the target is a plan or task container with `State: closed`;
- the user explicitly overrides that exact edge by canonical target reference.

All other present targets remain unresolved.

## Procedure

For one run:

1. Read the supplied container.
2. Build the live edge sequence in document order. One edge is one waiting-step reference paired with one target reference.
3. Find the first live edge not yet processed in this run.
4. Resolve and evaluate the exact target from its live artifact and stable identity.
5. When the edge is unresolved, mark only that edge processed for this run and continue.
6. When the edge is finalized:
   1. create one subordinate `#### <target-reference> summary` inside the owning waiting step using the exact target text;
   2. record the target absence, finalized step or container outcome, or explicit override instruction and any user-stated reason;
   3. remove only that exact target from `Depends on`;
   4. reread the mutated container;
   5. when targets remain on the step, keep `State: waiting`;
   6. when no targets remain, write `Depends on: none` and change `waiting -> next`, or `waiting -> paused` when an independent local pause is already recorded;
   7. restart the scan from the reread container.
7. Stop when no unprocessed live edge remains.

## Must Not

- Do not select or activate a step.
- Do not mutate the dependency target.
- Do not consume an unresolved present edge.
- Do not remove more than one exact edge before rereading the container.
- Do not use `Related plans`, relationship roles, return conditions, wake-up receipts, or continuity prose as release authority.
- Do not create a second durable reconciliation status or receipt inside the container.
- Do not evaluate anything outside the supplied container, referenced live artifacts, and explicit overrides.

## Required Output

Report:

```text
Container: <path>
Edges evaluated: <count>
Edges finalized: <count>
Edges consumed: <count>
Summaries created: <count>
Unresolved edges: <count>
Unresolved edge sequence:
- <owning-step-reference> -> <target-reference>
- ...
Container mutations: <count>
Blocker: <none | exact failure>
```

Use `Unresolved edge sequence: none` when no unresolved edge remains. Otherwise report every unresolved edge exactly once as its owning waiting-step reference paired with its target reference, preserving the live edge sequence's document order. Do not deduplicate edges that share one target. When no edge finalizes, report the completed no-mutation run. Do not manufacture a summary or State transition.
