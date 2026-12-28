---
title: Planner Work Unit Lifecycle — SoT
standard_id: planner_work_unit_lifecycle
version: v35
status: active
source_reference: user requirement + planner skill + conversation phase discipline; waiting/dependency doctrine promoted on 2026-06-23; commit-backed closure adopted on 2026-06-25; canonical plan close sections adopted on 2026-07-22; terminality/objective close-readiness distinction adopted on 2026-07-24; shared Planner commit helper adopted on 2026-07-24; canonical work-unit heading ownership adopted on 2026-07-27; closure-guidance ownership consolidated on 2026-07-27; canonical task closure evidence adopted on 2026-07-27
---

# Planner Work Unit Lifecycle — SoT

## Status and intended role

This file is the concept Source of Truth for planner work-unit meaning, decomposition, structure, lifecycle stages, control states, and current-focus reporting.

It owns doctrine, not active turn routing. `openai/skills/planner/SKILL.md` and its gates import its lifecycle rules; gate-specific procedures remain with their owning gates.

## Real purpose

Make planner work progress through small, independently reviewable units without losing the final goal, current phase, evidence, or continuation state.

The planner should not produce one large implementation checklist that hides unresolved subject decisions, mixes multiple independent change stories, or jumps from discussion to execution without a visible transition.

The core discipline is:

> Decompose work into the smallest coherent units that can be discussed, approved, executed, validated, and reviewed independently while each produces a useful result that advances the containing plan.

“Smallest” does not mean mechanical micro-steps. A work unit should stay large enough to represent one coherent decision or change story.

## Source-owner placement

This file is the durable source owner for the shared meaning and lifecycle of plan, task, and step work units.

Derivative planner surfaces may import only the compact rules needed during active planning:

- progressive work-unit decomposition;
- container and step structure requirements;
- stage/state transition checks;
- dependency reference and State coupling;
- task materialization;
- whole-container semantic reconciliation after mutation;
- the ephemeral current-focus receipt.

`openai/skills/planner/dependency_reconciliation.md` owns the shared dependency-reconciliation procedure. The active Planner skill and gates remain routing surfaces and must point back to this SoT rather than restating doctrine.

## Core model

A **planner work unit** is either a plan/task container or one contained step.

A plan or task container has:

- repo-relative path identity;
- container `State: active | closed`;
- one or more contained steps;
- container-level objective, scope, evidence, and explicit close semantics appropriate to its kind.

A contained step has:

- a local stable `STEP-NN` identity scoped by its container path;
- a search-oriented Subject;
- progressive Implementation information;
- visible Stage, State, and `Depends on`;
- current Status info and an explicit statement of what completing the step must accomplish.

## Container semantic reconciliation

A plan or task container is one semantic state carrier. A local edit changes the meaning of the whole container even when the physical diff touches only one section.

After any plan or task mutation, reread the complete affected container and reconcile its objective, scope, non-goals, durable status, contained steps, dependencies, validation, and close readiness.

The post-mutation container must express one current decision state. A mechanism recorded as selected in any step must also be selected everywhere else that governs it; unresolved, rejected, deferred, executed, and validated claims must agree across the container.

Keep physical diffs surgical for isolation, but evaluate semantic correctness across the whole container before accepting or reporting the mutation.

## Work-unit kinds

### Plan

A plan is the lane-level container and close owner. Its container State is `active | closed`, independent of contained step State.

It owns:

- the final objective;
- scope and non-goals;
- durable lane state;
- step ordering and materialized task references;
- optional reference-only `Related plans` paths;
- validation strategy;
- close and commit readiness.

The plan is the sole durable Planner/Coder continuity owner. No separate command, skill, gate, companion file, or generated transfer artifact participates in continuity.

A plan may contain inline steps and thin stubs for materialized tasks. Creating another plan does not create a durable `originating` or `spawned` role. A cross-plan dependency exists only when a specific step records `Depends on`.

### Task

A task is the file-backed materialized form of exactly one plan step and remains inside that plan lifecycle. Its container State is `active | closed`, independent of task-local step State.

Use a task when one plan step needs substantial discussion, multiple task-local steps, durable evidence, or a reusable work packet. The task owns the substantive Subject, Implementation, evidence, status, and task-local steps. The plan step becomes a thin waiting stub that depends on the task work unit.

A task does not own separate lane state or a commit story.

### Step

A step is an inline work unit inside a plan or task. Step State is `ready | next | active | waiting | paused | completed | cancelled`.

A plan step may be materialized as a task. Otherwise, a step uses the shared step structure directly.

## Progressive decomposition rule

Choose the smallest coherent work unit with an independently useful result for the containing plan: one subject or change story that can be decided, executed when needed, validated, and reviewed on its own.

Split when parts need independent subject or source-owner decisions, change stories, or acceptance/validation lifecycles; in particular, when one part can complete, pause, be rejected, deferred, or reverted without invalidating the other, or when one discussion repeatedly blocks another.

Keep parts together when they share one outcome and acceptance boundary, even across packages, components, files, tests, and documentation. Mechanical edit count or bullet count does not establish independent work units.

Each unit states its subject, what completing it must accomplish, and the evidence that will establish that result.

## Stable identity and reference rule

A plan or task container is identified by its repo-relative path. It has no separate container ID or `Kind` field.

Every contained step has a stable local ID independent of generated Markdown heading slugs:

```text
STEP-01
STEP-02
```

Recommended heading shape:

```text
### STEP-01 — Define the partial-success contract
### STEP-02 — Add per-file failure evidence
```

Canonical references are:

```text
container      = <repo-relative-path>
contained step = <repo-relative-path>#STEP-NN
```

Within the same container, `STEP-NN` is sufficient. When the host document uses deterministic `§...` cross-references, it may additionally declare a hard anchor. Do not rely only on renderer-generated heading anchors.

## Shared minimum structure

Plans and tasks use this container kernel and heading topology:

```text
State: active | closed

plan or task:
    exactly one ## Work units
    every ### STEP-NN is a direct child of ## Work units

plan:
    optional ## Hooks is an H2 sibling of ## Work units
    ## Close readiness is an H2 sibling of ## Work units
    if State == closed:
        ## Closure evidence is an H2 sibling of ## Work units

task if State == closed:
    ## Closure evidence is an H2 sibling of ## Work units

close sections:
    contain no ### STEP-NN descendant
```

Every plan or task contains at least one step. When no decomposition is useful, one `STEP-01` owns the complete lifecycle.

Steps use this kernel inside `## Work units`:

```text
### STEP-NN — <title>

Stage: subject_discussion | implementation_discussion | execution | validation_evidence | final_review
State: ready | next | active | waiting | paused | completed | cancelled
Depends on: <canonical references or none>

#### Subject

<LLM-first synthetic explanation>

#### Implementation

<current implementation understanding, selected approach, or explicit pending statement>

#### Status info

<current facts needed to resume, verify, or close this step>
```

`Status info` is required, but its internal labels and bullet count are not a schema.

A materialized plan-step stub is the only exception to the full step body: it retains its local identity, Stage, State, and task-container `Depends on` reference, but no parallel substantive Subject, Implementation, evidence, or status.

A plan adds objective, scope, optional `Related plans`, validation strategy, durable lane status and evidence, and the exact plan-level close sections defined below. A task adds its parent-plan reference, acceptance criteria, substantive materialized-step content, and task-local steps.


## Plan close sections

This section is the sole owner of the exact plan-level close-section content contract. Heading placement follows `## Shared minimum structure`. Planner skills and gates may require, update, or verify these sections by reference; they must not copy this schema.

```text
if plan State == active:
    require exact heading: ## Close readiness
    record:
        eligibility verdict
        unresolved blockers, or none
        remaining work required before close, or none

if plan State == closed:
    retain terminal ## Close readiness
    require exact heading: ## Closure evidence
    record:
        closure reason
        remaining-work outcome
        primary close set
        close validation
        dependency reconciliation
```

`Close readiness` is current derived state, not a second step State or an activity log. Update it when terminality, plan-objective progression, dependencies, validation, documentation reconciliation, accepted lane delta, or commit readiness changes. For a closed plan, terminal Close readiness records why the plan was eligible at the start of closure and must not claim unresolved in-lane blockers or remaining work.

Plan `## Closure evidence` is written only as part of closure and is the single plan-level durable record supporting committed closure. Its required information classes are fixed, but prose, bullets, or a compact evidence matrix may carry them; no bullet count or subfield labels are prescribed.

Apply this contract whenever Planner creates, mutates, or closes a plan.

## Task close section

This section is the sole owner of the task-level close-section contract.

```text
if task State == active:
    ## Closure evidence is absent

if task State == closed:
    require exact heading: ## Closure evidence
    record:
        closure reason
        remaining-work outcome
```

Task `## Closure evidence` may also record task-local acceptance, validation, primary-scope, and dependency evidence when material. No fixed subfield labels or bullet count are required. Tasks do not use `## Close readiness`.

Apply this contract whenever Planner closes or verifies a task. Commit-backed meaning remains owned by `## Commit-backed closure` below.

## Subject field

The `Subject` field is a fresh-chat-safe, search-oriented synthetic explanation.

Its purpose is to help an LLM recover the work unit through exact, semantic, or fuzzy search without needing recent chat context.

It should state:

- what behavior, capability, contract, or problem the unit concerns;
- why the unit exists;
- what boundary or distinction matters;
- important names, symbols, paths, or terms likely to be searched;
- what outcome would count as progress.

It should not be:

- a keyword dump;
- a copy of the title;
- implementation detail disguised as subject doctrine;
- dependent on “this,” “that,” “the above,” or recent conversation context.

## Implementation field

The `Implementation` field is progressive and must remain truthful to the current stage.

During `subject_discussion`:

```text
Pending. No implementation decision is accepted yet.
```

During `implementation_discussion`, it records:

- candidate mechanisms;
- selected and rejected mechanisms;
- constraints;
- acceptance criteria;
- known implementation risks.

During `execution`, it records:

- exact intended files and behavior changes;
- current execution scope;
- discovered implementation facts;
- deviations that require returning to discussion.

After execution, it records actual changed behavior and files rather than preserving stale proposed wording.

## Stage and state are separate

Stage answers what kind of work is happening for a step. State answers container lifecycle for plans/tasks or eligibility/control for steps.

Canonical Stage values apply only to steps:

```text
subject_discussion | implementation_discussion | execution | validation_evidence | final_review
```

Plan and task container State is:

```text
active | closed
```

Step State is:

```text
ready | next | active | waiting | paused | completed | cancelled
```

`ready`, `next`, and `active` are selection states. `waiting` and `paused` are ineligible control states. `completed` and `cancelled` are terminal step states. `next` is optional; `ready -> active` remains valid. Zero or more steps may be `next`, at most one step per container may be `active`, and an active container may have zero active steps.

A completed step retains `Stage: final_review; State: completed`.

De facto work and durable State must agree: a step whose current Stage work is actually being performed must be `State: active`. If the user explicitly authorizes work on exactly one eligible `next | ready` step, the active Planner mutation owner persists `next | ready -> active` as part of entering that work; a separate `\PLAN \NEXT \SELECT` is unnecessary. `\PLAN \NEXT \SELECT` remains the explicit selection-only path.

A plan or task remains `active` when all contained steps are terminal. Terminality of every contained step is a necessary closure precondition.

For a task, terminal contained steps establish ordinary close eligibility under `## Task close section`. For a plan, terminal contained steps do not by themselves establish positive `## Close readiness`; the plan must have no unresolved **in-lane** objective work. When an Agile plan has no nonterminal plan-level work unit, objective progression through `openai/skills/planner/agile_plan_mode.md` must finish before positive close readiness is derived. The valid terminal outcomes are `objective_satisfied` (the objective was achieved) or `objective_superseded` (an explicit user-authorized decision retired the objective and transferred remaining work to an identified current successor). For `objective_superseded`, require independently supported supersession authority, a verified successor owner, terminal contained steps with truthful completed/cancelled partial-work evidence, and no unassigned in-lane obligation; record the transferred work and successor in `## Close readiness` and `## Closure evidence`. Supersession **never** claims implementation or validation of cancelled work and never closes the successor. Both outcomes are consumed for close readiness rather than stored as new container State or metadata; only Close Gate's commit-backed transaction establishes `State: closed`.

Only an explicit user-requested close accepted by Close Gate may begin closure. Durable close evidence follows the plan- or task-specific close-section contract above and is not container lifecycle metadata.

## Commit-backed closure

Closure is complete only when Git HEAD contains the complete accepted lane result, the target container's `State: closed`, and the required closure evidence for that container kind.

The complete accepted lane result may span earlier commits. The primary closure commit-set contains only the remaining uncommitted accepted lane changes plus the planner close-set. It excludes changes already present in Git HEAD and unrelated dirty files or hunks.

Commit intent is target-sensitive: closing a plan uses `lane close`; closing a task uses `task close` inside the containing plan's lane.

Close Gate writes the live closure, supplies the exact commit intent and scope, and routes each primary or dependency-release commit through `openai/skills/planner/commit_transaction.md`. The helper owns the canonical exact-change commit procedure and uses Local Git metadata for concrete mechanics.

When the helper fails before a commit can have been created or establishes that HEAD did not advance, Close Gate returns the target to `State: active` and removes every safely isolatable close-only mutation while preserving accepted lane changes and unrelated user work. Any close-only mutation that cannot be isolated from intervening user work remains visible as reported cleanup residue rather than being overwritten.

When success cannot be established and a commit may exist, Close Gate performs no rollback, cleanup, retry, unstage, dependency reconciliation, or another Git write. It inspects and reports live HEAD/index/worktree evidence and stops. After the helper reports primary commit success and Close Gate's independent HEAD verification passes, Close Gate may invoke ordinary dependency reconciliation on affected containers. Dependency reconciliation remains independent of close and commit semantics. Close Gate derives any optional mechanical `dependency release` commit from the actual scoped before/after diffs and routes only those isolated reconciliation changes through the shared helper.

A worktree-only or index-only `State: closed` is a resumable incomplete close operation, not successful closure. Rerunning the exact close command retries the commit. If that retry establishes that HEAD did not advance, Close Gate applies the safe failure rule above. A target already closed with evidence in Git HEAD and no remaining accepted lane delta is idempotently already closed and must not create an empty primary commit.

Keep container State limited to `active | closed`. Pre-mutation blockers and commit transaction outcomes are operation results, not durable lifecycle metadata. Never roll back accepted lane changes, unrelated user work, or a commit that may already exist.

## Lifecycle pipeline

Default forward pipeline:

```text
subject_discussion
  -> implementation_discussion
  -> execution
  -> validation_evidence
  -> final_review
  -> state: completed
```

The pipeline is strict about visible transitions, but it is not a waterfall.

Allowed loopbacks:

- execution exposes a subject conflict -> `subject_discussion`;
- execution exposes an implementation conflict -> `implementation_discussion`;
- validation fails because the mechanism is wrong -> `implementation_discussion`;
- validation fails because execution is incomplete -> `execution`;
- final review finds a defect -> `implementation_discussion` or `execution`;
- paused work resumes -> return to its retained stage.

When Stage or State changes, replace `Status info` with the current facts that justify and explain the resulting state. Do not preserve a transition checklist as history.

## Stage entry rules

A new work unit normally starts at `subject_discussion`.

It may start at a later stage only when prior-stage decisions are already settled by an authoritative parent plan, task, source document, or user instruction.

When starting later, `Status info` must point to the inherited source and state what is already settled.

Example:

```text
Stage: execution
State: active

#### Status info
- Prior subject and implementation decisions are inherited from §step_01_contract_decision.
- Code execution has not started.
```

This prevents repetitive discussion while preserving the decision chain.

## Stage completion expectations

### Subject discussion

Must establish:

- the real problem or desired outcome;
- governing boundaries and non-goals;
- the decision criteria;
- unresolved subject questions.

### Implementation discussion

Must establish:

- selected mechanism or an explicit unresolved choice;
- rejected mechanisms when they remain plausible;
- files, APIs, or artifacts likely to be affected;
- validation and review strategy;
- execution consent state when relevant.

### Execution

Must establish:

- exact changes actually made or attempted;
- deviations from the accepted implementation;
- blockers and failures;
- whether execution remains inside the approved work unit.

### Validation evidence

Must establish concrete evidence:

- command, tool, or review method;
- inputs and scope;
- expected condition;
- observed result;
- pass, fail, blocked, waived, or not-run;
- remaining validation gaps.

Use `validation_evidence` rather than `test_evidence` as the canonical stage name because planner work also covers documentation, routing, schemas, live probes, and manual review.

### Final review

Must establish:

- focused diff or artifact review result;
- compatibility and stale-residue findings;
- whether the work unit achieved the result required for completion;
- whether follow-up belongs in the same unit, a new task, or a spawned plan;
- final state transition.

## Status info rules

`Status info` is the live progress record, not a prose activity log or fixed schema.

Record only the current facts needed to resume, verify, or close the step. Do not create empty or synthetic fields, retain superseded chronology, or copy another step's live State or focus. Keep the step's current result and the result required for completion recoverable.

## Dependency and waiting model

`Depends on` is the live set of unresolved dependency targets. For an unfinished step, non-empty `Depends on` occurs if and only if `State: waiting`. Ready, next, active, paused, completed, and cancelled steps use `Depends on: none`.

Reference the smallest durable owner of the awaited decision:

- same-container step: `STEP-NN`
- another plan/task container: `<repo-relative-path>`
- a step in another container: `<repo-relative-path>#STEP-NN`

Use one list item per target. Multiple targets use implicit all-of semantics. Any-of, mixed, or nested expressions are unsupported; represent complex release logic as one actual target work unit.

A dependency edge finalizes when the exact live target is absent, a target step is `completed | cancelled`, a target plan/task is `closed`, or the user explicitly overrides that exact canonical edge. Dependency reconciliation evaluates lifecycle state only; it does not determine whether a close or commit operation succeeded. An override applies only to the named edge.

A waiting step's reconciled result retains one `#### <target-reference> summary` for each finalized edge removed, recording the target's absence, finalized outcome, or explicit override and any user-stated reason. Only finalized edges are removed. If unresolved targets remain, keep `State: waiting`; otherwise write `Depends on: none` and use `State: next`, or `State: paused` when an independently recorded local pause still applies. Dependency reconciliation never activates a step.

`paused` means local withholding with an observable resume condition and `Depends on: none`. Explicit user resume or proof of that condition restores `State: ready`. Another work unit's lifecycle instead requires a dependency.

## Task materialization rule

A task is the file-backed materialized form of one plan step. Inside the plan's canonical `## Work units` section, the plan step becomes a non-substantive waiting stub:

```text
### STEP-NN — <title>

Stage: <retained stage>
State: waiting
Depends on: <task-path>
```

The task container path is the dependency target. The task owns all substantive work. When the live task container is `State: closed`, dependency reconciliation writes the task summary, removes the task edge, and applies the ordinary release rule. The `Related task` field is not used.

The materialization relationship requires no reciprocal relationship record, return condition, or wake-up receipt.

## Related plans

`Related plans` is optional reference-only context. It implies no direction, hierarchy, ownership, dependency, waiting, blocking, return obligation, or stored `originating`/`spawned` role. Operational cross-plan relations are expressed only by a step's `Depends on`.

## Task-local steps

A task may contain steps inside its canonical `## Work units` section using the same minimum structure and local IDs:

```text
### STEP-01 — <title>
### STEP-02 — <title>
```

Their canonical identities are `<task-path>#STEP-01` and `<task-path>#STEP-02`. Task-local steps may progress independently, but the task owns their combined acceptance and the result required for task completion.

Do not create a task inside a task.

When a task-local step needs an independent lifecycle, cross-owner routing, or another development cycle, invoke the Spawn Gate and create a separate plan. Do not store an `originating` or `spawned` relationship role.

## Current-focus rule

Current focus is derived from durable container/step State and is not stored as a separate pointer.

An `active` step is selected focus. When no step is `active` and exactly one gate-valid step is already `State: next`, that step is projected focus. Projection preserves the durable `next` State only while no work is being performed on that step.

For every planner-active response with active or projected focus, emit:

```text
Current container: <repo-relative-container-path>
Container step: <step-id> — <title> | <step-stage> | <step-state>
```

When an existing container has neither active nor projected focus, emit:

```text
Current container: <repo-relative-container-path>
Container step: none selected
```

When Planner is active for standalone `\COMMIT` and no plan/task container exists, emit:

```text
Current container: none
Container step: none selected
```

The receipt is ephemeral. `Current container` names the exact plan or task path when one exists and uses `none` only for standalone `\COMMIT` with no plan/task container. `Container step` reports the focused step and its durable Stage/State, or `none selected`. Projected focus is represented only by this receipt and retains `State: next`.

## Current-unit selection

Run dependency reconciliation before selection. If one step is already `active`, it owns the turn. Otherwise identify at most one eligible step using this order:

1. required blocker resolution or Stage loopback;
2. required validation or final review;
3. `next` candidates;
4. ordinary `ready` candidates;
5. plan-level close obligation when no step is selected.

Audit mode projects exactly one surviving `next` candidate before selection. A `ready` candidate remains a proposed next action until it is selected or authorized work begins. Select mode persists one explicit `next | ready -> active` selection.

When several `next` candidates exist, use current durable context to resolve selection. Other `next` steps remain unchanged unless their own eligibility or priority changes.

## Completion and control rules

A step may become `completed` only when its subject is settled, implementation is recorded or inherited, authorized execution is complete or legitimately unnecessary, validation evidence and final review are complete, it achieved the result required for completion, and follow-up is absent or materialized.

A plan or task does not become completed. Its container remains `active` until an explicit accepted close begins a commit-backed closure transaction; successful closure requires `State: closed` and closure evidence in Git HEAD.

Use `cancelled` when a step should not resume; record the reason, last valid Stage, partial-work outcome, and superseding unit when one exists.

Record closure evidence under the contract for the container kind; do not create a container disposition field.

## Adoption ownership

Durable rollout state belongs in the adoption plan:

```text
openai/concepts/_plans/planner_work_unit_lifecycle_adoption.plan.md
```

The adoption plan owns trials, derivative planner updates, validation, and any later validator decision. This SoT owns the meaning those changes must preserve.

## Related sources

- `openai/skills/planner/SKILL.md` — active Planner entrypoint and state-maintenance routing.
- `openai/skills/planner/commit_transaction.md` — shared exact-change commit procedure for standalone commit and Close Gate.
- `openai/skills/planner/agile_plan_mode.md` — Agile plan creation and objective progression after terminal plan-level work.
- `openai/skills/planner/dependency_reconciliation.md` — shared dependency-reconciliation procedure.
- `openai/skills/planner/next_gate.md` — next-unit selection after reconciliation.
- `openai/skills/planner/spawn_gate.md` — independent-lifecycle classification.
- `openai/skills/planner/close_gate.md` — explicit plan/task container closure and close-set validation.

- `openai/concepts/conversation_phase_discipline__sot.md` — conversation-phase meaning and intentional loopbacks.
- `openai/concepts/llm_first_rule_type__sot.md` — LLM-first judgment with deterministic guardrails.
- `openai/concepts/llm_document_clarity.md` — fresh-chat safety and term discipline.
