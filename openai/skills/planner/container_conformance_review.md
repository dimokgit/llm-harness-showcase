---
title: Planner Container Conformance Review
pip_type: EVAL
pip_scope: per_task
pip_priority: governing
standard_id: planner_container_conformance_review
version: v3
last_pip_update: 2026-08-23
activation: workflow_event
artifact_role: planner_container_conformance_review
owner_skill: openai/skills/planner/SKILL.md
status: active
source_reference: openai/concepts/planner_work_unit_lifecycle__sot.md
---

# Planner Container Conformance Review

## Purpose

Evaluate one intended Planner plan or task container for lifecycle and whole-container conformance, then return a native `PASS | FAIL | BLOCKED` result with concrete evidence to the invoking Review workflow.

## Authority boundary

`openai/concepts/planner_work_unit_lifecycle__sot.md` owns plan, task, step, heading topology, Stage, State, dependency, materialization, completion, and closure meaning.

This helper owns bounded conformance evaluation and its local rerun after a Review-authorized Planner plan/task correction. `openai/skills/review/SKILL.md` owns activation, route-set selection, route order, and continuation between top-level routes.

## Activation

Run only when Review L0 selects this helper under `openai/skills/review/SKILL.md` and supplies positive intended-container identity and review-materiality evidence.

Record the supplied activation evidence. Do not independently select this route, rebuild the route set, or activate from path, filename, `_plans/` location, Markdown form, frontmatter, or isolated `plan`, `task`, or `STEP` vocabulary.

A request to inspect this helper reads it as source. A request to perform Planner-container conformance review routes through Review L0.

## Inputs

Required:

- exact repo-relative target-container path;
- the complete readable target container;
- the lifecycle SoT;
- the invoking Review context needed to identify the reviewed patch and already-returned specialized-owner results.

Load linked evidence only when a material target claim requires it.

## Reviewed unit and evidence

The complete target container is the minimum reviewed unit, even when one step or section is named.

Use these evidence boundaries:

- load both a materialized task and its parent-plan stub when either side claims materialization;
- load only direct live `Depends on` targets and their exact stable identities;
- treat `Related plans` as context only;
- load a cited note only as evidence for the material claim that cites it;
- load source files, diffs, specialized-owner results, and working-tree Git evidence only when needed to test an implementation, validation, or completion claim;
- require Git HEAD evidence for `State: closed`, successful-close, committed-result, or commit-backed closure claims.

Proven target absence is evaluable lifecycle evidence. Missing required container content is a defect. Required evidence that is unreadable, unresolved, or authority-conflicting is a blocker.

## Run corridor

1. Read the lifecycle SoT and the complete target container.
2. Record the positive activation evidence supplied by Review L0.
3. Resolve the smallest linked-evidence set required by material claims.
4. Evaluate deterministic consistency.
5. Evaluate whole-container semantic truth.
6. Apply terminal precedence.
7. When a `FAIL` correction is limited to Planner plan/task files, apply it through Planner's normal lifecycle and mutation rules, then restart this conformance review from step 1.
8. Emit the native result and evidence.

## Deterministic consistency

Evaluate the current lifecycle SoT contract, including:

- exactly one `## Work units` section;
- every `### STEP-NN` as a direct child of `## Work units`;
- every applicable plan or task close section as an H2 sibling of `## Work units`, with no `### STEP-NN` descendants;
- valid container and step Stage/State values;
- required step fields and unique local step identities;
- at most one active step per container;
- `Depends on` and `waiting` coupling;
- canonical direct dependency resolution;
- task/stub materialization shape;
- completed-step Stage and evidence requirements;
- HEAD-backed closure claims.

## Semantic truth

Evaluate whether the complete container expresses one recoverable current decision state, including whether:

- Subject and Implementation remain truthful to the current stage;
- objective, scope, non-goals, status, steps, dependencies, and validation agree;
- decomposition remains coherent;
- a pause is local and has an observable resume condition;
- validation and final-review evidence support the claimed result;
- each completed step achieved the result required for completion;
- source and Git evidence support material implementation or closure claims.

Treat a missing local restatement or hypothetical counterexample as a conformance defect only when evidence shows that it makes a material container claim false, contradicts its governing owner, or permits materially different execution.

Complete the material whole-container review even after finding one defect. Inter-route fail-fast behavior remains owned by Review L0.

## Terminal result

Apply this precedence:

```text
FAIL > BLOCKED > PASS
```

- `FAIL` — evaluated evidence proves a deterministic violation or semantic contradiction. Report any unrelated blocker without replacing `FAIL`.
- `BLOCKED` — no defect is proven, but required evidence or authority cannot be evaluated without invention.
- `PASS` — every material claim is evaluable and no defect or blocker remains.

## Output

Emit only the native result and evidence:

```text
Planner container conformance result: PASS | FAIL | BLOCKED

Target container: <repo-relative-path>
Activation evidence: <positive identity and materiality evidence>

Reviewed unit:
- primary container: <path>
- linked evidence: <exact paths/results, or none>

Deterministic findings:
- <location> | <observed fact> | <result> | <required correction or none>

Semantic findings:
- <location> | <observed conflict> | <result> | <required correction or none>

Blockers:
- <exact missing, unreadable, or conflicting evidence, or none>

Side effects: <none | corrected Planner plan/task paths before rerun>
```

Do not emit an outer-action, stop/continue, route-selection, or next-route field.

## Side-effect boundary

Automatic mutation is limited to a `FAIL` correction composed only of Planner plan/task files and follows Planner's lifecycle and whole-container mutation rules before this review restarts. All other side effects remain out of scope: work selection, closure, source patching, staging, commit, Review or L1 invocation, later-route selection, and route-set rebuilding.
