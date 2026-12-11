---
name: planner
description: >
  Maintain active plan state for Coder lanes. Use when a plan already drives the chat,
  or when the user asks to create planning structure, audit whether a plan remains relevant,
  reconcile a closed plan, spawn a new plan from an oversized task, determine or select the next valid planner action,
  prepare a planner-lane handoff, close and commit an exact plan/task container, prepare a commit,
  or produce a validation-first change list. When the focused work unit is in subject or implementation discussion,
  deterministically invoke Grilling's frontier check before complementary domain specialists frame the discussion.
argument-hint: "Describe the active plan lane or desired planning outcome, for example: update the lane plan, audit plan relevance, reconcile a closed plan, find or select the next planner action, prepare a planner-lane handoff, close and commit an exact container, spawn a plan from a task, prepare a commit, or produce a validation-first change list."
skill_type: orchestrator

---

# Planner

Coordinate durable plan/task lifecycle, active focus, delegated gates, and continuation. Planner is the lane-state orchestrator, not an alternative owner of subject doctrine, repo rules, component contracts, or delegated gate procedures.

## Activation and authority

Activate when an existing plan carries the lane; the user manages a plan, task, or note; a Planner/commit command is invoked; a handoff needs Planner state; or the work requires planning, validation strategy, a staged change list, or durable lane continuity. An ordinary discussion unrelated to active Planner state leaves this skill dormant. Discussion about an active container uses `discuss-only`.

Active user decisions, subject/project SoTs, repo/component instructions, runtime/tool contracts, and narrower lane artifacts govern their own scope. Planner maintains their accepted lane state without replacing their authority.

When adopting or resuming an active Planner lane for this chat, apply the continuity ownership boundary in `openai/skills/chat-context/SKILL.md` if a matching active subject context exists. The plan and its owned artifacts are the sole durable continuity carrier.

## Action routing

Resolve one action mode from the user's request and live lane state. For overlapping modes, use this precedence:

`close > commit > handoff > relevance > reconcile > spawn > next > plan > maintain > create > discuss-only`.

`\PLAN \FINALIZE [current | <plan path>]` is a direct entry: run `openai/skills/planner/finalization_sequence.md` using `openai/skills/multi-turn-execution/SKILL.md`.

| Mode | Trigger and owner |
| --- | --- |
| `close` | `\PLAN \CLOSE <repo-relative-container-path>` → `openai/skills/planner/close_gate.md`. This authorizes the exact primary close commit and the Close Gate's bounded integrity-repair and dependency-release commits. |
| `commit` | `\COMMIT` or independent staging/commit request → `openai/skills/planner/commit_transaction.md`, with exact intent and file/fragment scope. No plan is created solely for this operation. |
| `handoff` | Planner-lane handoff or generic Handoff preflight with an active plan or future-critical Planner state → Planner state preflight, then `openai/skills/handoff/SKILL.md` owns composition and transfer. |
| `relevance` | `\PLAN \RELEVANCE <repo-relative-container-path>` → `openai/skills/planner/relevance_gate.md`; audit-only. |
| `reconcile` | `\PLAN \REC <repo-relative-closed-plan-path>` → `openai/skills/planner/closed_plan_reconciliation.md`; report-only unless separately authorized to patch. |
| `spawn` | `\PLAN \SPAWN` or an independent-lifecycle split → `openai/skills/planner/spawn_gate.md`. |
| `next` | `\PLAN \NEXT` → `openai/skills/planner/next_gate.md` for mutation-free audit; `\PLAN \NEXT \SELECT` authorizes only dependency reconciliation and persistence of one valid selection. |
| `plan` | `\PLAN` or discussion-ready planning → Planner's ordinary planning corridor. |
| `maintain` | Accepted durable state changes in an active plan → Planner's ordinary maintenance corridor. |
| `create` | Durable planning is required without an active plan → Planner's plan-creation corridor. |
| `discuss-only` | Active Planner state is relevant, but no durable change is accepted → answer and report focus without mutation. |

## Execution corridor

When full history-backed reconciliation of the active lane is explicitly requested, compose `openai/skills/chat-context/full_reconciliation.md` within the existing maintenance or handoff-preflight corridor. Consume its recovery evidence here; do not activate Chat Context or start a second Planner invocation. Ordinary maintenance and handoff do not require FULL.

1. Read the exact current container when one exists, focused step (Stage, State, `Depends on`), required linked artifacts, controlling lane sources, and mode-specific evidence. Resolve a container path from explicit input or active Planner state, not recent-chat guesswork. Execute the lifecycle checks below and the selected gate; do not reload the entire lifecycle SoT merely because a plan/task mutation is contemplated. For source-owned exact close-section content, read only the corresponding named SoT section when that content is created, changed, or verified.
2. For subject or implementation discussion in the focused work unit, invoke `openai/skills/grilling/SKILL.md` before complementary domain specialists. Grilling owns the subject frontier; Planner retains lifecycle, mutation, consent, and durable lane state. Persist settled Grilling outcomes only when they become Planner state.
3. For any non-`relevance` mode using an active plan/task as current reasoning context, evaluate `openai/skills/planner/relevance_gate.md`'s `## Use When` before the mode corridor. Use one exact target and current independent evidence. A `RETAIN` continues; `PRUNE` continues only within the returned safe context without relying on obsolete material; `SUPERSEDE | RESET` blocks the pending mode until clean context is accepted. This preflight is mutation-free. Apply it mid-corridor if new evidence triggers it.
4. Run the selected owner/mode and honor its evidence, authorization, STOP conditions, and returned state. A delegated `evidence result` is information, not a Planner mutation. A `state result` already contains the gate's authorized reconciled Planner mutations; use its live state rather than repeating them.
5. For `plan | create | maintain`, decide whether durable continuity is needed: an explicit plan request, existing active plan, or material risk of losing decisions, dependencies, validation, or progress across turns. Create/maintain the plan only then; otherwise keep the response non-durable. Decompose into the smallest coherent independently reviewable work units, each with evidence sufficient to establish its completion.
6. Before authorized work on one eligible `next | ready` step, persist `State: active` and reconcile. Selection-only `\PLAN \NEXT \SELECT` stops after its bounded state change.
7. For `plan | maintain | handoff`, if the resulting existing Agile plan has no nonterminal plan-level work unit, run `openai/skills/planner/agile_plan_mode.md` as its progression precondition. Use its returned focus or objective-satisfied/superseded close-readiness evidence; preserve successor and unimplemented-work caveats on supersession. On `BLOCKED`, stop. For handoff, refresh durability facts from the resulting live plan. Other modes do not run this progression precondition.
8. Resolve focus from the resulting live graph: retain the active step or one unique gate-valid projected `next`; otherwise report none selected. Preserve the actual step identity and Stage/State. Emit the user-facing continuation and universal receipt below.

For a Producer completing its last delegated step, honor the established Consumer return obligation via `openai/per_turns/two_chat_agentic_loop__aos.md`. Report a missing transport mechanism rather than inventing one. Stop at the requested lane action unless implementation is authorized.

## Mutation invariants

The lifecycle SoT (`openai/concepts/planner_work_unit_lifecycle__sot.md`) owns shared meaning, not a routine full-file execution dependency. The checks below are Planner's consumer-specific projection, not a competing SoT. `openai/skills/planner/agile_plan_mode.md` owns new-plan creation and accepted Agile recovery; `PREDEFINED` follows lifecycle decomposition.

For any plan/task creation, mutation, or post-write reconciliation, apply the applicable executable checks:

- **Topology and identity:** Container identity is its repo-relative path, with no separate container ID or Kind field; container `State` is `active | closed`. Require exactly one `## Work units`, at least one unique stable local `### STEP-NN` directly under it, and no step heading inside close sections. Plan-level `## Hooks` is an optional sibling H2.
- **Step kernel:** A substantive step has `Stage`, `State`, `Depends on`, and subordinate `#### Subject`, `#### Implementation`, `#### Status info`. Stages: `subject_discussion | implementation_discussion | execution | validation_evidence | final_review`; step States: `ready | next | active | waiting | paused | completed | cancelled`. At most one step in each container is active; any number of steps may be `next`. Only a materialized plan-step stub omits substantive fields.
- **Lifecycle truth:** Authorized work on one eligible `next | ready` step activates it before execution. `completed` requires `Stage: final_review`, a settled subject, recorded/inherited implementation, authorized execution completed or legitimately unnecessary, validation and final-review evidence, and the required completion result. `cancelled` retains reason, last valid Stage, and partial-work outcome. Stage normally progresses in order but may begin later with inherited decisions, or loop back for subject/implementation conflicts and failed validation/review. `Subject` stays recoverable without chat history, `Implementation` reflects the current Stage, and `Status info` contains current continuation facts, not obsolete chronology.
- **Dependencies:** Every step has nonempty canonical `Depends on` if and only if `State: waiting`; `ready | next | active | paused | completed | cancelled` require `Depends on: none`. Targets are `STEP-NN` locally, `<container-path>`, or `<container-path>#STEP-NN` elsewhere. Multiple targets are all-of. Only the exact target's absence, step terminality, container closure, or user override finalizes an edge. On release, preserve the edge summary, return to `next` or independently justified `paused`, never activate automatically; `paused` otherwise has no dependencies and resumes to `ready` only on its local condition or explicit user resumption. `Related plans` never releases work.
- **Materialization:** One task materializes exactly one plan step; the plan retains only a `waiting` stub with its Stage and `Depends on: <task-path>`. The task must identify its parent plan, state acceptance criteria, and own the substantive work and any task-local steps. Validate both the task and its parent stub; tasks do not nest. Independent lifecycle work routes to Spawn Gate.
- **Close structure:** A plan has sibling `## Close readiness`; only a closed plan has sibling `## Closure evidence`. A task has no `## Close readiness`, and `## Closure evidence` is absent while active and required when closed. Their exact information classes remain **only** in the SoT's `## Plan close sections` and `## Task close section`; read that named section on demand rather than copying its schema here or into a gate. Terminal steps alone do not make an Agile plan close-ready; invoke Agile Plan Mode for objective progression. Only explicit accepted `\PLAN \CLOSE` may initiate closure; it is valid only after Close Gate verifies the complete accepted result, closed container, and closure evidence in Git HEAD; worktree-only closure is incomplete.

When the lifecycle SoT changes, the source-change owner must invoke existing Skill Maintenance and Review against affected Planner projections before claiming runtime integration. This impact review is source maintenance, not a per-mutation SoT read.

Before each Planner-owned plan/task mutation:

- Establish claimed authority independently of the target container. Persist user-accepted, selected, required, or verified claims only with corresponding evidence. Keep model inference proposed/assumed/unresolved, and leave open user decisions for discussion.
- If adding plan-level `STEP-NN` units, apply `openai/skills/planner/plan_step_gate.md` to every proposed unit against the complete candidate context. Require matching `Disposition: RETAIN` results for all proposed step identities before writing any. This gate supplies evidence, not mutations; task-local steps remain governed by the executable lifecycle checks above. `\SCOPE \STEP` may use the gate for subject guidance.

After **each** Planner-owned plan/task mutation, including inside a delegated gate:

```text
reread the complete affected container
validate the lifecycle checks above and reconcile objective, scope, status,
    steps, dependencies, evidence, validation, and close readiness against selected gate results
if reconciliation fails:
    STOP downstream work and report the contradiction
if a plan changed and reconciled:
    run its matching plan.updated hook before accepting the state result
```

A reconciled plan's optional sibling `## Hooks` section may declare `plan.updated` with a plan-local action and its target/desired outcome. On plan creation or change, execute a matching declared action using ordinary file tools under the existing mutation authorization and the target's own authority. Hook labels identify actions, not executable commands. Task-only changes do not emit `plan.updated`. Report incomplete hooks and remaining divergence rather than claiming full success.

A delegated gate applies these invariants before returning a state result; Planner does not reapply its mutation.

## Artifact contract

- The sole mandatory durable lane carrier is `<topic>.plan.md` in the relevant subtree's `_plans/`. It records material objective, decisions, state, evidence, blockers, validation, and close/commit readiness.
- A substantial same-lifecycle plan step may materialize as `<topic>.task_NN.<task_name>.md`; reusable reasoning may be recorded as `<topic>.note_NN.<note_name>.md`. Link existing task/note artifacts from the plan. Independent-lifecycle work routes to Spawn Gate.
- Container identities are repo-relative paths. Each container has at least one local `STEP-NN` and passes the executable lifecycle checks above; the SoT remains the source owner for meaning and exact close-section information classes. Record lane status rather than commit hashes.
- Maintain durable status when accepted decisions, execution, validation, review, pause, cancellation, blockers, dependencies, selection, or closure materially change.
- Other source/wiki/spec/usage/architecture mutations require authority from the governing project workflow; Planner's lane-state authority alone does not grant it.

## Output contract

Follow the repo-wide evidence-reporting rule when presenting validation, blockers, status, commit readiness, or next-step evidence. Before the universal receipt, emit exactly:

```text
Current state: <settled, in-progress, blocked, or awaiting selection in subject terms>
Expected from you: <nothing, or the exact decision, authorization, input, or external action>
After that: <assistant's next action under current authorization or after the user acts>
```

Then emit one focus receipt:

```text
Current container: <exact repo-relative plan/task path>
Container step: <STEP-NN — title> | <Stage> | <State>
```

When no focused step exists, use `Container step: none selected`. For standalone `\COMMIT` without a container, use `Current container: none` and `Container step: none selected`. A projected `next` retains durable `State: next` until selected or activated; a closed reconciliation target normally has no focus.

Report only the sections needed: objective, state/constraints, plan or delta, validation, next action. Include changed paths and lane status when artifacts change. For each newly persisted plan-level step, emit:

```text
Plan-step gate: <STEP-NN — title> — RETAIN — openai/skills/planner/plan_step_gate.md — evaluated before persistence
```

Mode-specific outputs: `relevance` includes target, `RETAIN | PRUNE | SUPERSEDE | RESET`, evidence, risks, safe context, follow-up, and `planner-state mutation result: not authorized`. `spawn` includes source, target plan, and any `Depends on` wait edge. `close` preserves Close Gate's result plus this continuation/receipt. `handoff` returns this exact continuation/receipt to Handoff for transport rather than emitting a competing version.

If an action needs unreadable required sources, credentials, services, or attachments, stop the affected action and identify the exact blocker; a change-list is preferable to invented implementation.
