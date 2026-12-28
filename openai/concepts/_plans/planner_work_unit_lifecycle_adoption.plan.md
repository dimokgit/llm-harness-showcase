# Planner Work Unit Lifecycle Adoption Plan

Source doctrine: `openai/concepts/planner_work_unit_lifecycle__sot.md`

## Plan state

State: active

### Subject

Adopt the Planner Work Unit Lifecycle doctrine across real planner artifacts without immediately expanding `openai/skills/planner/SKILL.md`. The lane must prove that stable work-unit IDs, search-oriented Subject sections, Stage/State separation, status transitions, task-local steps, and the current-focus receipt improve complex lane continuity without creating DBR or excessive update burden.

Important searchable surfaces include `planner_work_unit_lifecycle__sot.md`, `replace_texts_multi_file_partial_success.plan.md`, planner `SKILL.md`, `next_gate.md`, `spawn_gate.md`, `close_gate.md`, stable step IDs, lifecycle stages, and universal container/step reporting.

### Implementation

Use progressive adoption:

1. preserve the promoted SoT as the doctrine owner;
2. use one complex code/tool lane and one docs/concept lane to test the work-unit model under manual application;
3. use that pre-integration evidence only to settle the thin planner integration contract and provisional doctrine concerns;
4. promote/compile the accepted executable subset into `openai/skills/planner/SKILL.md` and the narrow owning gates;
5. exercise the integrated planner behavior on a real lane and collect expected-versus-observed transition evidence;
6. revise doctrine only when the integrated trial proves a doctrine problem rather than an implementation or lane-local error;
7. decide deterministic validation only after the integrated planner trial shows which mechanical checks would prevent recurring failures.

STEP-05 uses the accepted eleven-surface Markdown migration boundary: five governing lifecycle/Planner owners plus six current adoption/compression graph artifacts. No non-Markdown code, configuration, staging, or commit is included.

### Status info

- Current result: STEP-05 remains completed and authoritative; the incremental compression path is parked, and adoption STEP-06 now waits on the fresh Planner rebuild plan.
- Open decision or blocker: `openai/skills/_plans/planner_skill_fresh_rebuild.plan.md` must close before the integrated behavioral trial can activate; that plan currently waits on Skill Creator and source-derivative materialization.
- Evidence: the accepted direction created separate Skill Creator and Planner candidate-and-replacement lanes, paused the compression task, and redirected the exact STEP-06 dependency from the parked compression container to the Planner lane.
- Next transition: continue `openai/skills/_plans/skill_creator.plan.md#STEP-01`; the adoption container has no selected step.
- Completion effect: provides the lifecycle-integrated Planner surface required by the fresh rebuild and the later real-lane behavioral trial.

## Related plans

- `openai/skills/_plans/planner_skill_kernel_compression.plan.md`
- `openai/skills/_plans/skill_creator.plan.md`
- `openai/skills/_plans/planner_skill_fresh_rebuild.plan.md`

These paths are context-only. Operational ordering is expressed by step-local `Depends on`.

## Objective

Make planner work-unit lifecycle structure usable and durable in real Coder lanes while keeping doctrine, active planner behavior, and lane-local state in their correct ownership layers.

## Scope

In scope:

- trialing the SoT on one complex tool/code lane;
- using this adoption lane as the initial docs/concept-lane trial;
- evaluating exact and semantic retrieval value of Subject sections;
- evaluating the manually applied work-unit model before integration without treating that as proof of planner behavior;
- deciding the minimum planner skill and gate integration contract;
- updating planner skill/gates after STEP-04 settles that contract;
- running a post-integration behavioral trial that exercises Stage/State transitions, universal container/step receipts, milestone updates, cross-plan dependency release, loopbacks, and dependency reconciliation;
- deciding whether a validator is justified only after integrated behavior is observed;
- maintaining plan state throughout the lane.

Out of scope until a later work unit authorizes it:

- changing non-Markdown code or configuration;
- rewriting all historical plans into the new format;
- creating task-inside-task hierarchies;
- replacing existing Spawn Gate or Close Gate doctrine wholesale;
- adding a validator before trial evidence identifies useful deterministic checks;
- changing the partial-success tool implementation while testing planner structure.

## Work units

### STEP-01 — Promote the work-unit lifecycle doctrine

Stage: final_review
State: completed

Depends on: none

#### Subject

Promote the accepted Planner Work Unit Lifecycle working draft into a durable concept Source of Truth, remove draft-only authority language, settle the v1 open decisions, and separate rollout planning from doctrine.

#### Implementation

The exact authoritative draft was moved from `openai/concepts/planner_work_unit_lifecycle__working_draft.md` to `openai/concepts/planner_work_unit_lifecycle__sot.md`. Front matter and draft-only sections were updated in place. The SoT now owns doctrine and points rollout state to this matched adoption plan.

#### Status info

- Current result: the promoted lifecycle SoT remains active at the canonical path and is now version v4; the old working-draft path remains absent.
- Open decision or blocker: none for promotion.
- Evidence: promotion-time SHA-256 after the initial v1 update was `2c1b8baefb6414904014b29a86d1e6721d2570db28f26ba3e36d73c9910f585c`; subsequent doctrine versions are recorded in the active SoT.
- Next transition: completed after focused docs review and path/reference validation in this lane.
- Completion effect: the adoption lane can now treat the SoT as governing doctrine.

### STEP-02 — Trial the lifecycle on the partial-success tool lane

Stage: final_review
State: completed

Depends on: none

#### Subject

Use `mcps/filesystem-mcp-server/_plans/replace_texts_multi_file_partial_success.plan.md` and its plan as the first complex code/tool-lane trial. The trial tests whether a small routing layer can make contract discussion, execution slices, evidence, and final review independently traceable while preserving the existing detailed narrative.

#### Implementation

Applied the minimum routing-layer design:

- added plan-level work-unit state and current-unit reporting;
- added five stable work units for contract, planning isolation, independent execution, response/docs evidence, and final review;
- preserved the existing Decisions, files, tests, validation, worktree, and non-goal sections as supporting detail;
- renamed `Proposed implementation sequence` to `Implementation details referenced by work units` so it no longer competes as a second execution owner;
- updated the plan with the current unit, lifecycle state, remaining contract blocker, and next transition;
- changed no Local Repo production code or planner runtime file.

#### Status info

- Current result: the code/tool trial completed the full lifecycle through STEP-05, preserved current-unit routing across multiple implementation slices, recorded `190/190` focused validation, and exposed a final-review loopback after the implementation lane had been marked completed.
- Open decision or blocker: none inside STEP-02; STEP-03 and STEP-04 consumed the loopback and review-findings evidence.
- Evidence: at trial completion, the implementation pair retained completed implementation state while the independent review-findings plan owned remediation; final review reproduced stale-plan overwrite and applied-but-unverified hazards; the Git index remained clean.
- Next transition: completed; no further transition remains inside STEP-02.
- Completion effect: supplied both positive routing evidence and concrete failure-mode evidence consumed by the thin planner integration contract.

### STEP-03 — Evaluate this adoption lane as the docs/concept trial

Stage: final_review
State: completed

Depends on: none

#### Subject

Use this matched adoption plan as the initial docs/concept-lane trial of the promoted work-unit structure. Evaluate whether the common kernel remains clear when the work changes doctrine, planning artifacts, and planner derivatives rather than production code.

#### Implementation

Final-review verdict:

- update the adoption pair at meaningful evidence milestones that change its own result, blocker, next transition, or cross-lane routing; do not mirror every target-lane transition or ordinary turn;
- classify the owner bypass primarily as a lane-local routing/execution error, exposed by a planner-derivative integration gap; the SoT already assigns adoption ownership and requires visible status updates, so the evidence does not yet prove a doctrine defect;
- retain the independent review-findings plan because the confirmed defects require multiple subject decisions, their own validation lifecycle, and a focused commit boundary;
- allow the implementation plan to remain a historical completed slice only when it no longer claims clean final review or commit readiness and explicitly depends on the review-findings work;
- keep the adoption pair summary-level, the implementation pair historical, and the findings pair operational; maintaining three matched pairs is proportionate because they own distinct responsibilities and do not mirror each other's internal transitions.

#### Status info

- Current result: the docs/concept trial completed final review, and its accepted classification was consumed by STEP-04 and the completed STEP-05 migration.
- Open decision or blocker: none inside STEP-03.
- Evidence: the user caught the adoption-owner bypass; target and findings pairs remained locally recoverable; the SoT already named adoption ownership and status-update obligations; STEP-04 classified the defect as lane-local execution error plus a planner-derivative integration gap; STEP-05 completed the resulting migration.
- Next transition: completed; no further transition remains inside STEP-03.
- Completion effect: established milestone-based adoption maintenance, preserved the findings owner, and supplied the classification inputs consumed by STEP-04.

### STEP-04 — Settle the planner integration contract and provisional doctrine delta

Stage: final_review
State: completed

Depends on: none

#### Subject

Map the six accepted derivative rules from `planner_work_unit_lifecycle__sot.md` to the active planner surfaces and define their validation cases. This step decides placement and wording, not whether promotion occurs. The manually applied trials may define expected behavior, but they must not be reported as proof that the planner behaves correctly before STEP-05 implements the doctrine.

#### Implementation

Implemented integration mapping:

- `openai/skills/planner/SKILL.md` references the lifecycle SoT, preserves progressive decomposition and artifact-mutation gates, routes narrow mechanics to their owning gates, and emits the universal `Current container / Container step` receipt without storing focus;
- `openai/skills/planner/next_gate.md` calls dependency reconciliation before selection, preserves blocker and Stage-loopback priority, and selects at most one contained step from reconciled State;
- `openai/skills/planner/spawn_gate.md` preserves one level of task-local steps, creates a separate plan for independent-lifecycle work, stores no plan-creation role or wake-up receipt, and adds a canonical dependency edge only for an explicit wait;
- `openai/skills/planner/close_gate.md` resolves one exact plan/task container, calls dependency reconciliation before close checks, validates a non-empty terminal step set and complete close-set, changes only container `State: active -> closed`, and records closure reason as ordinary evidence;
- milestone-based adoption checkpoints remain required when evidence, blockers, selected-step State, or routing materially change;
- the planner-owner bypass remains evidence for stale-owner and silent-switch guards, not proof of a doctrine defect;
- SoT revisions were limited to ambiguities independently established by TASK-06 and the migration review;
- STEP-06 remains responsible for expected-versus-observed validation of dependency reconciliation, Stage/State transitions, planner-active discussion, milestone updates, cross-plan dependency release and continuation, loopbacks, and fresh-chat recovery;
- validator candidates remain deferred until integrated behavior is exercised.

#### Status info

- Current result: the clause-level integration contract and static validation matrix were frozen, reviewed, and consumed by the completed STEP-05 migration.
- Open decision or blocker: none inside STEP-04.
- Evidence: review identified and corrected the overbroad Spawn Gate criteria, duplicate Next Gate spawn policy, planner-active discussion gap, and missing Close Gate work-unit terminalization rule; STEP-05 implemented and validated the resulting eleven-surface contract.
- Next transition: completed; no further transition remains inside STEP-04.
- Completion effect: supplied the source-owner-correct thin derivative contract consumed by STEP-05 without claiming pre-integration behavioral correctness.

### STEP-05 — Promote the thin executable subset into planner surfaces

Stage: final_review
State: completed
Depends on: none

#### Subject

Promote the accepted path-based container model, step-only Stage ownership, canonical dependency targets, universal container/step receipt, and shared close semantics across the eleven governing and live-graph Markdown surfaces.

#### Implementation

Implemented the accepted migration in five governing owners and six current operational-graph artifacts. Containers now use repo-relative path identity plus `State: active | closed`; contained steps use local `STEP-NN`, Stage, State, and canonical `Depends on`; whole-container dependencies use bare paths; Planner output uses the universal receipt; Close Gate uses one validated plan/task close-set without structured disposition metadata.

#### Status info

- Current result: follow-up Single-File Review completed with no remaining findings; the migration and the plan's own live record are both source-owner-correct.
- Open decision or blocker: none.
- Evidence: stale STEP-01 through STEP-04 state and implementation wording was corrected; the validation strategy was made time-neutral; detailed gate/task contracts were collapsed into authoritative pointers and outcome summaries; structural and exact-negative checks passed; every write preserved LF and the final newline.
- Next transition: completed; previously consumed dependency edges remain consumed, and no reconciliation mutation is required.
- Completion effect: confirms the migrated Planner surfaces and the adoption plan's live state before downstream continuation.

#### TASK-05 outcome

Detailed task: `openai/concepts/_plans/planner_work_unit_lifecycle_adoption.task_05.close_gate_relationship_audit.md`

TASK-05 closed on 2026-06-23 after promoting the dependency doctrine into lifecycle SoT and installing D9 in `openai/skills/planner/dependency_reconciliation.md`. The task file owns its detailed decisions, reconciliation evidence, and close audit.

#### TASK-06 outcome

Detailed task: `openai/concepts/_plans/planner_work_unit_lifecycle_adoption.task_06.container_stage_ownership_correction.md`

TASK-06 closed on 2026-06-24 after accepting the path-based container model, universal container/step receipt, explicit shared close contract, and eleven-surface migration boundary. `openai/concepts/_plans/planner_work_unit_lifecycle_adoption.task_06.container_stage_ownership_correction.md#STEP-02` owns the receipt decision, and `openai/concepts/_plans/planner_work_unit_lifecycle_adoption.task_06.container_stage_ownership_correction.md#STEP-03` owns the migration-scope decision; the task file retains the detailed rationale and review record.

#### STEP-05 promotion result

- Lifecycle SoT v4 owns the promoted container, step, dependency, and receipt doctrine.
- Planner Skill and the Next, Spawn, and Close gates own the compact executable behavior and point back to the SoT.
- `dependency_reconciliation.md` remains the separate D9 mechanics owner and received no STEP-05 write.
- The five governing surfaces and six active graph artifacts were migrated and reviewed; exact dependency summaries remain in the affected waiting steps.
- TASK-05 and TASK-06 edges were finalized and consumed without recreating relationship roles, return conditions, wake-up receipts, or durable focus pointers.

### STEP-06 — Exercise integrated planner behavior on a real lane

Stage: implementation_discussion
State: waiting
Depends on: openai/skills/_plans/planner_skill_fresh_rebuild.plan.md

#### STEP-05 summary

STEP-05 completed the authorized eleven-surface migration. Lifecycle SoT v4 and the Planner gates now use path-based containers, local `STEP-NN` identities, canonical dependency targets, the universal container/step receipt, and the shared explicit-close model. Focused Boundary Ownership Review and 11/11 byte-safety checks passed.

#### Subject

Run a real planner lane through the integrated work-unit behavior and compare expected versus observed results. The trial must exercise dependency reconciliation, Stage/State transitions, meaningful milestone updates, cross-plan dependency release and continuation, final-review loopbacks, and fresh-chat recovery using only canonical dependencies and container/step State.

#### Implementation

After the fresh-rebuild plan container finalizes and its outcome is consumed, select one representative real lane and record:

- initial active-step selection and inherited decisions;
- subject-to-implementation-to-execution-to-validation-to-final-review transitions;
- pause/resume behavior and milestone artifact updates;
- one cross-plan dependency finalization, D9 edge consumption, and `waiting -> next` release;
- one loopback or blocked-next-action check;
- fresh-chat recovery from the matched artifacts;
- concrete expected condition, observed result, pass/fail disposition, and remaining gap for each behavior.

Do not treat manually updated artifacts from STEP-02 or STEP-03 as sufficient evidence for this unit.

#### Status info

- Current result: lifecycle integration remains complete; the post-integration behavioral trial is gated only on the fresh Planner rebuild plan.
- Open decision or blocker: `openai/skills/_plans/planner_skill_fresh_rebuild.plan.md` must close before this trial activates.
- Evidence: the Planner candidate-and-replacement plan replaces parked compression as the owner of the final Planner entrypoint surface and records exact prerequisites on Skill Creator and source-derivative materialization.
- Next transition: activate at `implementation_discussion` after the fresh-rebuild plan closes and its outcome is consumed; then select the trial lane and evidence protocol.
- Completion effect: provides the first valid evidence of whether the final rebuilt Planner behavior is correct and identifies any remaining doctrine, derivative, rebuild, or lane-local defects.

### STEP-07 — Decide whether deterministic validation is justified

Stage: subject_discussion
State: waiting
Depends on: STEP-06

#### Subject

Decide whether stable IDs, allowed Stage/State values, required sections, duplicate IDs, unresolved task paths, completed units missing final-review evidence, or multiple active steps in one container should be mechanically validated. The decision must be based on failures observed after planner integration, not on manual-trial speculation or a desire to encode semantic doctrine as a rigid schema.

#### Implementation

Pending STEP-06 evidence. Prefer no validator when integrated planner behavior and review are sufficient. If justified, separate deterministic syntax/consistency checks from LLM-first decomposition and transition judgment.

#### Status info

- Current result: validator disposition is explicitly deferred until the integrated behavioral trial completes.
- Open decision or blocker: no post-integration evidence yet identifies a recurring mechanically preventable failure.
- Evidence: lifecycle SoT v4 identifies candidate checks but does not require implementation; pre-integration manual trials cannot establish validator necessity.
- Next transition: activate after STEP-06 records final-review evidence and named remaining gaps.
- Completion effect: records either a focused validator plan or an explicit evidence-based no-validator decision.

### STEP-08 — Final adoption review and close readiness

Stage: final_review
State: waiting
Depends on:
- STEP-06
- STEP-07

#### STEP-05 summary

STEP-05 completed the lifecycle-integrated Planner surface across the eleven accepted Markdown artifacts. Exact stale-contract searches, full readback, complete tracked diff review, Boundary Ownership Review, and 11/11 LF/final-newline checks passed.

#### Subject

Perform the focused final review for doctrine ownership, planner derivative consistency, post-integration behavioral evidence, validator disposition, stale references, plan truthfulness, and lane closure readiness.

#### Implementation

Pending all prior work units. The final review should use scoped Git status/diff, exact path/reference checks, stale lifecycle wording search, the STEP-06 expected-versus-observed matrix, and recorded validation evidence.

#### Status info

- Current result: planner integration is complete; final adoption review remains waiting on STEP-06 and STEP-07.
- Open decision or blocker: the real behavioral trial and validator disposition remain incomplete.
- Evidence: the finalized STEP-05 outcome was consumed and summarized above; no integrated behavioral evidence exists yet.
- Next transition: resume when STEP-06 and STEP-07 have terminal states.
- Completion effect: produces a close-ready focused docs change set or a named remaining work unit.

## Validation strategy

Use cheapest relevant validation first for each docs-only slice:

1. read the changed files and confirm required sections, paths, IDs, Stage/State values, and reciprocal plan references;
2. exact grep for stale `working_draft`, candidate-source, draft-promotion, and unresolved-open-decision wording;
3. exact grep for the promoted SoT path from the adoption plan;
4. scoped Git status and unstaged diff review for only the lane files;
5. for planner skill/gate changes, verify every imported rule points to the SoT and does not duplicate full doctrine;
6. run any existing Markdown/xref validation only when the changed files use the governed syntax.

Markdown-only changes do not require Python AST or compile validation.

## Acceptance criteria

The lane is complete only when:

- SoT promotion is active and no stale working-draft owner remains;
- one complex code/tool lane and one docs/concept lane provide recorded pre-integration trial evidence;
- STEP-04 defines a thin executable integration contract without claiming pre-integration planner correctness;
- planner skill/gate integration is implemented, thin, and source-owner-correct;
- a real post-integration lane demonstrates active-step selection, lifecycle transitions, milestone updates, dependency reconciliation and release, loopbacks, and fresh-chat continuation with concrete expected-versus-observed evidence;
- Subject sections materially improve retrieval or are revised based on evidence;
- the structure does not produce DBR-level maintenance burden;
- every post-integration defect is classified as doctrine, derivative implementation, or lane-local execution and is resolved or materialized into a named unit;
- validator disposition is explicit and based on integrated behavior;
- focused final review is clean;
- plan state is final and truthful.

## Current next action

No adoption step is currently selectable. Continue `openai/skills/_plans/skill_creator.plan.md#STEP-01`; adoption STEP-06 waits on the fresh Planner rebuild plan.
