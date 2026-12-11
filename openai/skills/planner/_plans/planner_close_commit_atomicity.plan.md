# Planner Close Commit Atomicity Plan

## Plan state

State: closed

### Subject

Change `\PLAN \CLOSE <repo-relative-container-path>` from a worktree-only lifecycle mutation into a commit-backed closure transaction. A Planner container may report successful closure only when Git HEAD contains the complete accepted lane result, the target `State: closed`, and ordinary closure evidence.

The complete accepted lane result may span earlier commits. Close commits only the remaining accepted lane delta and planner close-set, never changes already in HEAD or unrelated dirt. Close Gate runs its own post-close reconciliation only after primary verification; dependency reconciliation itself remains a live lifecycle-only procedure.

Searchable surfaces include `planner_close_commit_atomicity`, `required commit on close`, `primary closure commit-set`, `closed-but-uncommitted recovery`, `task close`, `dependency release`, `close-transaction-failed`, and `State: closed in Git HEAD`.

### Implementation

The reviewed design coordinates three transaction owners while preserving one narrow shared procedure:

1. lifecycle doctrine owns commit-backed closure meaning and ordinary live dependency-finalization meaning as separate concerns;
2. Planner routing and Commit Gate make `\PLAN \CLOSE` sufficient authorization for the exact close transaction and optional release commit while preserving standalone `\COMMIT`;
3. Close Gate writes closure, attempts the commit, returns the target to `active` and removes close-only evidence when commit fails, then invokes ordinary dependency reconciliation only after verified success;
4. `dependency_reconciliation.md` remains limited to reading and reconciling live dependency edges in one supplied container.

The close transaction writes closure first and commits second. Commit failure returns the target to `active`, removes close-only evidence and staged close-only changes, and preserves all other work. After verified primary closure, a separate mechanical `dependency release` commit is created only when Close Gate can isolate actual reconciliation diffs.

### Status info

- The capability option dissection, owner-contract implementation, behavioral validation, and focused final review are complete.
- Dependency reconciliation remains live-only and independent of close and commit mechanics.
- Commit failure has one rule for normal and resumable close: set the target to `active`, remove close-only evidence and staged close-only changes, and preserve all other work.
- STEP-01, STEP-04, and STEP-05 are completed. STEP-02 and STEP-03 remain cancelled as absorbed units. Nine behavioral fixture outcomes and the final focused review pass with no in-lane correction.
- The complete accepted lane result is finalized. This lane-close transaction commits the remaining plan artifact; all unsafe-cleanup residue remains unrelated, unstaged worktree content.

### Closure evidence

- Closure reason: the commit-backed Planner close contract, recovery semantics, scope-isolation behavior, representative fixtures, and final focused review are complete.
- Remaining-work outcome: no work remains in this lane. Planner skill-type/AOS cleanup and Handoff-routing questions remain owned by their separate Planner maintenance lanes; preserved unsafe-cleanup fixture residue is unrelated user work.

## Related plans

- `openai/skills/planner/_plans/planner_commit_mode_llm_friendliness.plan.md`
- `openai/skills/_plans/planner_skill_fresh_rebuild.plan.md`
- `openai/concepts/_plans/planner_work_unit_lifecycle_adoption.plan.md`

These paths are context only. This plan owns the close/commit semantic change and has no unresolved dependency on them.

## Objective

Make `\PLAN \CLOSE <path>` a commit-backed, idempotent, narrowly scoped lane-closure transaction that reports `closed` only after the complete lane truth is present in Git HEAD.

## Accepted contract

```text
\PLAN \CLOSE <path>
  authorizes and requires:
    - close eligibility and dependency audit;
    - complete accepted lane-result verification;
    - remaining primary close-delta derivation;
    - closure-state and evidence mutation;
    - focused staging, staged review, and target-sensitive primary commit;
    - return to `active` and removal of close-only changes when commit fails;
    - primary Git HEAD verification;
    - post-close dependency reconciliation;
    - a separate dependency-release commit when reconciliation mutates dependents.

It never authorizes unrelated dirty files or hunks.
```

Core invariant:

```text
operation result = closed
if and only if
Git HEAD contains the complete accepted lane result,
the target State: closed,
and ordinary closure evidence.
```

The contract distinguishes:

```text
complete accepted lane result
  = accepted lane truth across existing and new commits

planner close-set
  = planner mutations required to represent closure

primary closure commit-set
  = remaining uncommitted accepted lane changes
    + planner close-set

post-close dependency-release set
  = dependent mutations produced only after primary HEAD verification
```

A plan target uses `lane close`; a task target uses `task close`; post-close mutations use `dependency release`.

## Required recovery behavior

```text
State: active
  -> run the normal close transaction

State: closed, closure absent from HEAD
  -> retry the incomplete close transaction

commit fails
  -> set State: active
  -> remove close-only evidence and staged close-only changes
  -> preserve all other work
  -> report close-transaction-failed

State: closed, closure already present in HEAD
  -> report already-closed; create no empty commit
```

The failure rule is identical for normal and resumable close. It does not restore a historical snapshot or introduce another recovery state.

## Scope

In scope:

- `openai/concepts/planner_work_unit_lifecycle__sot.md` closure semantics and separate live dependency-finalization doctrine;
- `openai/skills/planner/SKILL.md` close-mode intent, routing, Commit Gate caller-return behavior, and outputs;
- `openai/skills/planner/close_gate.md` transaction, recovery, failure, staging, commit, verification, and scoped post-close diff derivation;
- `openai/skills/planner/dependency_reconciliation.md` narrow live dependency-reconciliation procedure;
- complete-lane HEAD truth versus remaining close-delta derivation;
- target-sensitive plan/task close intent;
- idempotent already-closed handling;
- static and representative behavioral validation.

Out of scope:

- adding durable container States;
- committing unrelated dirty files;
- removing anything beyond close-only changes after commit failure;
- changing dependency-reconciliation ownership;
- changing Review skill or canonical review prompts;
- changing Wiki routing or making Wiki an owner of Planner behavior;
- reopening the historical commit-mode friendliness plan;
- replacing or rebuilding the entire Planner skill;
- staging or committing this plan merely because it was created.

## Review disposition

The accepted review requirements are:

- dependency reconciliation remains a caller-independent live lifecycle procedure;
- plan closure uses `lane close`; task closure uses `task close`;
- the complete accepted lane result may span earlier commits, while the primary commit contains only the remaining delta;
- Commit Gate returns to Close Gate when invoked instead of stopping the caller;
- commit failure sets the target to `active`, removes close-only evidence and staged close-only changes, and preserves all other work;
- already-closed output verifies existing HEAD closure without creating an empty primary commit;
- Close Gate may run ordinary reconciliation after primary verification and derive a separate mechanical release commit only from isolated actual diffs;
- dependency-release commits perform no unrelated stale-wording cleanup;
- reconciliation failure does not invalidate a committed target closure;
- no new durable State or broad user-work rollback is introduced.

No change is due in `openai/skills/review/SKILL.md` or its selected canonical prompts.

## Work units

### STEP-01 — Implement the commit-backed close owner contract

Stage: final_review
State: completed
Depends on: none

#### Subject

Implement one coherent required-commit close contract across lifecycle meaning, Planner command authorization, Close Gate orchestration, and Commit Gate caller-return behavior while preserving dependency reconciliation as an independent narrow procedure.

#### Implementation

- `planner_work_unit_lifecycle__sot.md` separates commit-backed close success from ordinary live dependency-finalization meaning and gives commit failure one simple cleanup rule.
- `SKILL.md` authorizes the exact primary and optional release commits, returns invoked Commit Gate results to Close Gate, removes only staged close-only changes after failure, and prevents cleanup edits from entering a mechanical release commit.
- `close_gate.md` writes the close-set, attempts the commit, returns normal or resumable failures to `active`, removes close-only changes, verifies successful closure, and derives any optional release set from isolated scoped reconciliation diffs.
- `dependency_reconciliation.md` remains unchanged and contains no close- or commit-specific behavior.

#### Status info

Focused review passed with no remaining findings. The owner chain is coherent: Close Gate owns close and failure cleanup, Commit Gate owns Git mechanics, lifecycle doctrine owns meaning, and dependency reconciliation remains commit-unaware. Completion effect achieved.

### STEP-02 — Implement the required-commit Close Gate transaction

Stage: final_review
State: cancelled
Depends on: none

#### Subject

This unit originally isolated the detailed Close Gate rewrite.

#### Implementation

The second focused review proved that changing Close Gate after the router and lifecycle doctrine would leave an executable contradiction. Its full implementation was therefore absorbed into STEP-01's atomic owner patch.

#### Status info

Cancelled as a separate future unit. Last valid Stage: execution. Partial-work outcome: the intended result is implemented under STEP-01; final review remains owned there. Superseding unit: STEP-01.

### STEP-03 — Add idempotent recovery and failure semantics

Stage: final_review
State: cancelled
Depends on: none

#### Subject

This unit originally isolated interrupted-close recovery and operation-result behavior.

#### Implementation

Normal, resumable incomplete, already-closed, and contradictory entry handling; `blocked-not-closed`; `close-transaction-failed`; no-empty-commit behavior; and narrow close-only failure cleanup are implemented in STEP-01's atomic Close Gate correction.

#### Status info

Cancelled as a separate future unit. Last valid Stage: execution. Partial-work outcome: the intended result is implemented under STEP-01; final review remains owned there. Superseding unit: STEP-01.

### STEP-04 — Validate scope isolation and behavior fixtures

Stage: final_review
State: completed
Depends on: none

#### STEP-01 summary

STEP-01 completed after focused review found no remaining owner-boundary or failure-path defects. Commit failure now returns normal and resumable closes to `active`, removes close-only changes, and preserves all other work.

#### STEP-03 summary

STEP-03 was cancelled after its complete recovery contract was absorbed into STEP-01's atomic owner patch. No separate implementation dependency remains.

#### Subject

Prove that the revised command closes and commits exactly one container story across clean, dirty, prior-commit, task, failure, recovery, and dependent-release scenarios.

#### Implementation

Validate at least:

```text
active terminal plan + clean focused lane -> verified primary lane-close commit
active terminal task -> verified task-close commit inside the containing lane
accepted lane portions already in HEAD -> not recommitted
untracked plan/task artifacts -> committed and closed in HEAD
shared file with intended and unrelated hunks -> only intended hunks committed
non-isolatable intended changes -> blocked-not-closed before close mutation
unresolved target dependency -> blocked-not-closed; no primary commit
staging, staged-review, or commit-creation failure -> target active; close-only evidence and staged close-only changes removed
failure cleanup cannot safely remove an intervening edit -> close-transaction-failed with visible residue
closed only in worktree/index -> retry commit; failure returns target to active
closed with evidence in HEAD and no delta -> already-closed; no empty primary commit
failed primary commit followed by cleanup -> live target active; ordinary dependency reconciliation leaves consumer waiting
successful post-close dependent release -> separate dependency-release commit
dependent reconciliation failure -> target remains committed closed; dependent remains waiting
unrelated dirty and staged changes -> untouched
```

Use document route traces and controlled repository fixtures. A real lane may be used only through its own exact `\PLAN \CLOSE <path>` authorization.

#### Static contract evidence — 2026-06-25

Method: reread the lifecycle SoT, Planner router and Commit Gate, Close Gate, dependency reconciliation, Next Gate, and this plan; inspect scoped Git status and tracked diffs; run exact residue and required-clause scans.

Observed result:

- PASS — ownership is separated: lifecycle meaning belongs to `planner_work_unit_lifecycle__sot.md`; routing and Git mechanics belong to `SKILL.md`; close orchestration belongs to `close_gate.md`; dependency reconciliation remains a live one-container procedure.
- PASS — `dependency_reconciliation.md` contains no Git HEAD, commit, staging, Close Gate, Commit Gate, or dependency-release semantics.
- PASS — target-sensitive intent is consistent: plan uses `lane close`, task uses `task close`, and post-close mutations use `dependency release`.
- PASS — complete accepted lane truth, remaining accepted lane delta, planner close-set, and primary closure commit-set remain distinct.
- PASS — `blocked-not-closed` and `close-transaction-failed` remain operation results; no new durable container State or disposition field exists.
- PASS — obsolete terminal-status close doctrine is absent from the active close contract.
- OBSERVATION — live `SKILL.md` again contains a Planner `handoff` mode and Handoff Gate, while lifecycle SoT resolved decision 12 excludes a separate continuity command, skill, or gate. This does not alter the higher-precedence close route and was not introduced or modified by this validation lane; retain it as unrelated Planner drift for its owning lane.

#### Route-trace evidence — 2026-06-25

- PASS — normal plan: `close` routing -> pre-close reconciliation -> terminal and delta audit -> live close-set -> Commit Gate with `lane close` -> HEAD verification -> `closed`.
- PASS — task close follows the same route with `task close`; no independent task lane is invented.
- PASS — accepted results already in HEAD are excluded before the primary commit-set is formed.
- PASS — a readable target absent from HEAD follows the uncommitted candidate route, so an untracked plan/task can enter the exact primary commit-set.
- PASS — intended hunks are isolated; unrelated dirty or staged content is excluded. Non-isolatable intended work stops before close mutation.
- PASS — unresolved dependency or terminal-step failure stops before Git-status, close-set, staging, or commit work.
- PASS — staging, staged-review, or commit-creation failure returns normal and resumable targets to `active`, removes close-only evidence and staged close-only changes, and preserves all other work.
- PASS — unsafe cleanup leaves visible residue and reports `close-transaction-failed` rather than overwriting intervening work.
- PASS — worktree/index-only closure follows resumable handling; failure uses the same return-to-`active` rule.
- PASS — committed closure with no remaining lane delta reports `already-closed` and creates no empty primary commit.
- PASS — after failed-commit cleanup, the live target is active, so ordinary dependency reconciliation does not finalize its consumers.
- PASS — dependent reconciliation begins only after primary HEAD verification; isolated mutations form one separate `dependency release` commit.
- PASS — post-close reconciliation or release-commit failure preserves the already verified target closure.

Static route result: all documented STEP-04 scenarios have a coherent single-valued route. Controlled Git fixtures are still required to prove actual index/worktree isolation and failure cleanup.

#### Behavioral fixture evidence — 2026-06-25

Fixture target: `ib_core/_plans/ticker_instrument_ambiguity_resolution.plan.md`

Observed transaction:

- Entry classification: resumable `State: closed` target absent from Git HEAD.
- Terminal audit: PASS; all five plan steps were terminal, and linked TASK-05 was closed with all four task-local steps completed.
- Fresh validation: `python -m compileall` passed for the focused Python files; `pytest ib_core/tests/test_manager_contract_resolution.py --maxfail=1` reported `21 passed`.
- Primary intent: `lane close`.
- Primary commit: `7a21a52e18e2763d0910b532c4f154fa66d6cc85` (`Close ticker ambiguity resolution lane`).
- Primary commit-set: the plan, linked TASK-05, `ib_core/contracts.py`, `ib_core/errors.py`, and only the ticker-ambiguity hunks from `ib_core/manager.py` and `ib_core/tests/test_manager_contract_resolution.py`.
- HEAD verification: PASS; committed target remained `State: closed` with closure evidence and complete accepted lane truth.
- Scope isolation: PASS; unrelated option-chain and CONTFUT work in the two shared Python files remained unstaged after the commit.
- Untracked artifact handling: PASS; the previously untracked plan and task entered the exact primary commit-set.
- Prior-HEAD exclusion: PASS; only the remaining lane delta and close artifacts entered the primary commit.
- Post-close reconciliation: no canonical unresolved `Depends on` consumer referenced the closed target; no dependency-release commit was required.
- Unrelated staged preservation: not exercised because the index was clean at entry.

Fixture coverage established:

```text
closed only in worktree -> successful resumable commit
untracked plan/task artifacts -> committed and verified in HEAD
shared files with intended and unrelated hunks -> only intended hunks committed
accepted lane portions already in HEAD -> not recommitted
unrelated dirty changes -> preserved
no dependent mutation -> no empty dependency-release commit
```

#### Controlled normal-close and dependency-release evidence — 2026-06-25

Fixture files:

```text
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_target.plan.md
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_consumer.plan.md
```

Observed transaction:

- Setup commit: `acf6c5b65bf764a7815d66bcadb797e1fcf2bdbd` contained exactly the active target and waiting consumer fixture forms.
- Pre-close reconciliation: zero target edges evaluated; no mutation.
- Entry classification: normal close from live and HEAD `State: active`.
- Terminal audit: PASS; target contained one `final_review | completed` step with `Depends on: none`.
- Primary intent: `lane close`.
- Primary commit-set: target fixture only.
- Primary commit: `e6b4b7f0982ef6f5f454a96fec4e84fb8ab1f4e4` (`Close controlled planner fixture`).
- Primary HEAD verification: PASS; target is `State: closed`, ordinary closure evidence is present, and no target delta remains.
- Post-close reconciliation: the consumer's exact whole-container edge finalized only after primary verification.
- Consumer mutation: one target summary, exact edge removal, `Depends on: none`, `waiting -> next`, current-status refresh, and no selection.
- Release intent: `dependency release`.
- Release commit: `788f43c6e47df30a50ec6a11f4d5ea3423208f98` (`Release controlled planner dependency`).
- Final fixture status: target and consumer paths are clean; consumer remains `State: active` with STEP-01 `validation_evidence | next`.

Fixture coverage established:

```text
active terminal plan in HEAD -> verified normal lane-close commit
target-only primary scope -> consumer excluded from primary commit
post-close reconciliation -> begins only after primary HEAD verification
finalized whole-container edge -> one summary + exact removal + waiting -> next
release mutation -> separate dependency-release commit
released step -> remains unselected
```

#### Already-closed idempotence evidence — 2026-06-25

A second exact `\PLAN \CLOSE` invocation targeted the same closed fixture.

Observed result:

- Provisional relationship: live `State: closed`; Git HEAD contains the same `State: closed` form and ordinary closure evidence.
- Pre-close reconciliation: zero target edges; no mutation.
- Terminal audit: PASS; the contained step remains `final_review | completed` with `Depends on: none`.
- Scoped Git status: target and consumer clean; staged `0`, unstaged `0`, untracked `0`.
- Scoped diff against `HEAD`: empty for both fixture paths.
- Remaining accepted target delta: none.
- Final classification: `already-closed`.
- Primary commit-set: empty; no empty `lane close` commit created.
- Post-close reconciliation: no unresolved canonical consumer edge remains; the only target references are the finalized summary and explanatory fixture text.
- Dependency-release set: empty; no second release commit created.
- Target and consumer mutation: none.

```text
closed with evidence in HEAD and no delta -> already-closed
already-closed -> no empty primary commit
consumed dependent edge -> no duplicate summary or release commit
```

#### Controlled task-close evidence — 2026-06-26

Fixture files:

```text
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_task_close.plan.md
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_task_close.task_01.close_target.md
```

Observed transaction:

- Setup state: PASS; Git HEAD contained exactly the active parent and active task fixture forms before close.
- Pre-close task reconciliation: zero edges evaluated; no mutation.
- Entry classification: normal close from live and Git HEAD task `State: active`.
- Terminal audit: PASS; the task contained one `final_review | completed` local step with `Depends on: none`.
- Primary intent: `task close`.
- Primary commit-set: task target only; the parent was excluded.
- Primary HEAD verification: PASS; the task is `State: closed`, ordinary closure evidence is present, and no task delta remains.
- Parent preservation: PASS; the parent remained `State: active` throughout the primary transaction.
- Post-close reconciliation: the parent's exact task-container edge finalized only after primary verification.
- Parent mutation: one task summary, exact edge removal, `Depends on: none`, and `waiting -> next`; the step remained unselected.
- Release intent: `dependency release`.
- Release verification: PASS; the release commit contains only the parent reconciliation diff.
- Final fixture status: target and parent paths are clean; parent container remains active with STEP-01 `validation_evidence | next`.

Fixture coverage established:

```text
active terminal task in HEAD -> verified task-close commit
task-only primary scope -> parent excluded from primary commit
task close -> parent lane remains active
post-close parent reconciliation -> begins only after task HEAD verification
materialized-task edge -> one summary + exact removal + waiting -> next
release mutation -> separate dependency-release commit
released parent step -> remains unselected
```

#### Controlled unresolved-dependency blocker evidence — 2026-06-26

Fixture files:

```text
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_unresolved_dependency.blocker.plan.md
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_unresolved_dependency.close_target.plan.md
```

Observed transaction:

- Setup commit: `ad290c8f677a16ea3f99300347ac3968a689389d` contains exactly the active blocker and active close-target forms.
- Live-versus-HEAD inspection: target and blocker have an empty scoped diff against `HEAD`; target is `State: active` in both live and committed forms.
- Pre-close container: `openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_unresolved_dependency.close_target.plan.md`.
- Edges evaluated: `1`.
- Edges finalized: `0`.
- Edges consumed: `0`.
- Summaries created: `0`.
- Unresolved edges: `1`.
- Unresolved edge sequence: `openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_unresolved_dependency.close_target.plan.md#STEP-01 -> openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_unresolved_dependency.blocker.plan.md`.
- Container mutations: `0`.
- Resolver blocker: none; reconciliation completed normally with one present unresolved target.
- Exact next planner action: resolve, close, or explicitly override the blocker plan edge before retrying this target close.
- Target State: `active -> active`.
- Terminal audit: not run, as required after the unresolved-edge result.
- Git-status, close-set, and commit-set derivation: not run after reconciliation.
- Staging and commit: not run; no primary or release commit created.
- Final operation result: `blocked-not-closed`.

Fixture coverage established:

```text
present active dependency target -> unresolved edge
unresolved pre-close edge -> no target mutation
unresolved pre-close edge -> no terminal audit or Git transaction
active target in HEAD -> blocked-not-closed, not already-closed
```

#### Controlled non-isolatable close evidence — 2026-06-26

Fixture files:

```text
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_non_isolatable.close_target.plan.md
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_non_isolatable.note_01.shared_lane_surface.md
```

Observed transaction:

- Setup state: Git HEAD contains the active terminal target and the linked note baseline form.
- Pre-close reconciliation: edges evaluated `0`; edges finalized `0`; edges consumed `0`; summaries created `0`; unresolved edges `0`; container mutations `0`; blocker `none`.
- Provisional relationship: target live `State: active`; target Git HEAD `State: active`; target path clean against `HEAD`.
- Linked accepted artifact: the exact shared-surface note path above.
- Terminal audit: PASS; one contained step is `final_review | completed` with `Depends on: none`.
- Scoped index state: clean; staged paths `0`.
- Scoped worktree state: target clean; linked note has exactly one unstaged replacement hunk.
- Exact existing hunk:

```diff
-Surface value: baseline
+Surface value: lane-result-complete + unrelated-user-edit
```

- Complete accepted lane result already in HEAD: the active target setup and linked note baseline.
- Remaining accepted lane delta outside HEAD: `lane-result-complete` inside the mixed replacement line.
- Unrelated user work in the same exact line: `unrelated-user-edit`.
- Planner close-set that would be required after prerequisites pass: target `State: closed` plus ordinary closure evidence.
- Isolatability result: FAIL. No exact existing path or hunk contains only the accepted lane portion.
- Synthetic intermediate text such as `Surface value: lane-result-complete` is forbidden by the fixture and would overwrite the actual worktree story.
- Final target classification: normal-close candidate with an unmet pre-mutation prerequisite.
- Target State: `active -> active`.
- Planner close-set applied: no.
- Primary closure commit-set: not formed because the linked accepted delta is not safely isolatable from unrelated work.
- Staging, staged review, and commit creation: not run.
- Failure cleanup: not applicable because no close mutation or staging occurred.
- Post-close dependency reconciliation: not run because primary closure did not occur.
- Final operation result: `blocked-not-closed`.

To retry this exact target close, the accepted note delta must first become safely isolatable without removing, rewriting, or absorbing the unrelated user portion. No such correction was authorized by this fixture invocation.

Fixture coverage established:

```text
active terminal target + linked accepted delta -> terminal audit passes
accepted and unrelated text in one replacement line -> no exact lane-only hunk
non-isolatable normal close -> blocked before State mutation
pre-mutation blocker -> no staging, commit, or cleanup
unrelated user text -> preserved exactly
```

#### Controlled commit-creation failure attempt — 2026-06-26

Fixture files:

```text
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_commit_failure.close_target.plan.md
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_commit_failure.note_01.accepted_lane_result.md
```

Observed transaction:

- Setup state: PASS; Git HEAD contained the active terminal target and linked note baseline.
- Pre-close reconciliation: edges evaluated `0`; edges finalized `0`; edges consumed `0`; summaries created `0`; unresolved edges `0`; container mutations `0`; blocker `none`.
- Entry classification: normal close from live and Git HEAD `State: active`.
- Terminal audit: PASS; one `final_review | completed` step with `Depends on: none`.
- Remaining accepted lane delta: one exact linked-note replacement, `Lane result: baseline -> Lane result: accepted-change`.
- Isolatability: PASS; the accepted delta occupied its own path and hunk.
- Primary intent: `lane close`.
- Primary commit-set: target close-set plus accepted linked-note delta.
- Staged review: PASS; exactly those two paths were staged.
- Unrelated preservation before commit: PASS; the non-isolatable mixed-line note remained unstaged and excluded.
- Intended failure mechanism: invoke `Local_Git_Write.git_commit` with an empty message.
- Observed result: the tool accepted the empty message and created a successful commit with an empty commit message.
- Failure cleanup: not run because commit creation did not fail.
- Primary HEAD verification: PASS; target is committed `State: closed`, closure evidence is present, accepted note change is in HEAD, and both paths are clean.
- Unrelated preservation after commit: PASS; the non-isolatable mixed-line note remains dirty and unstaged.
- Post-close dependency discovery: no canonical unresolved `Depends on` consumer references the closed target; no release mutation or release commit was required.
- Final close operation result: `closed`.
- Commit-failure fixture result: FAIL; the selected failure mechanism is invalid through the current `Local_Git_Write` surface and produced no cleanup evidence.

Important distinction:

```text
close transaction behavior observed: successful committed closure
commit-failure cleanup behavior observed: not exercised
```

The earlier isolated raw-Git assumption that an empty message aborts commit does not hold for `Local_Git_Write.git_commit`. Do not reuse this mechanism. A replacement fixture must force a concrete staging, staged-review, or commit-creation failure through the actual tool surface without rewriting history, mutating repository-wide Git configuration, or relying on hooks.

#### Controlled staged-review failure evidence — 2026-06-26

Fixture files:

```text
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_staged_review_failure.close_target.plan.md
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_staged_review_failure.note_01.accepted_lane_result.md
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_staged_review_failure.note_02.unrelated_staged_sentinel.md
```

Observed transaction:

- Setup state: PASS; Git HEAD contained the active terminal target, accepted-note baseline, and sentinel baseline.
- Pre-close reconciliation: edges evaluated `0`; edges finalized `0`; edges consumed `0`; summaries created `0`; unresolved edges `0`; container mutations `0`; blocker `none`.
- Entry classification: normal close from live and Git HEAD `State: active`.
- Terminal audit: PASS; one `final_review | completed` step with `Depends on: none`.
- Initial index scope: PASS; staged paths `0`.
- Remaining accepted lane delta: accepted note `Lane result: baseline -> Lane result: accepted-change`.
- Unrelated controlled delta: sentinel `Sentinel value: baseline -> Sentinel value: unrelated-staged-change`.
- Isolatability: PASS; both deltas occupied separate exact paths and hunks.
- Planner close-set: target `State: active -> closed` plus ordinary provisional closure evidence.
- Intended primary commit-set: target close-set plus accepted note delta.
- Intended staging review: PASS; exactly target and accepted note were staged.
- Controlled failure injection: PASS; sentinel path was then staged before full staged review.
- Full staged review: FAIL as designed; actual staged paths were target, accepted note, and unrelated sentinel, while the intended primary set contained only target and accepted note.
- Failed phase: staged review.
- Commit creation: not run.
- Cleanup target mutation: target restored from provisional `State: closed` to its exact committed `State: active` form; close-only evidence removed.
- Cleanup index result: target restoration was staged, removing all target staged and unstaged deltas against Git HEAD.
- Accepted preservation: PASS; accepted note remains staged at `Lane result: accepted-change`.
- Unrelated staged preservation: PASS; sentinel remains staged at `Sentinel value: unrelated-staged-change`.
- Other unrelated preservation: PASS; the pre-existing non-isolatable mixed-line note remains dirty and unstaged.
- Git HEAD movement: none; the setup commit remains HEAD.
- Post-close dependency reconciliation: not run.
- Final operation result: `close-transaction-failed`.

Final scoped state:

```text
target live State: active
target Git HEAD State: active
target staged delta: none
target unstaged delta: none
accepted note staged delta: present
unrelated sentinel staged delta: present
commit creation: not run
post-close reconciliation: not run
final result: close-transaction-failed
```

Fixture coverage established:

```text
clean pre-close index -> normal close may begin
exact intended staging -> target + accepted note only
unexpected unrelated staged path -> staged-review failure
staged-review failure -> no commit creation
failure cleanup -> target active and close-only target staging removed
accepted staged work -> preserved
unrelated staged work -> preserved
unrelated unstaged work -> preserved
```

#### Controlled unsafe-cleanup residue evidence — 2026-06-26

Fixture files:

```text
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_unsafe_cleanup.close_target.plan.md
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_unsafe_cleanup.note_01.accepted_lane_result.md
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_unsafe_cleanup.note_02.unrelated_staged_sentinel.md
```

Observed transaction:

- Setup and preparation: PASS; Git HEAD contained the active terminal target and both note baselines, while the accepted and sentinel line replacements were prepared unstaged.
- Pre-close dependency reconciliation: edges evaluated `0`; edges finalized `0`; edges consumed `0`; summaries created `0`; unresolved edges `0`; container mutations `0`; blocker `none`.
- Entry classification: normal close from live and Git HEAD `State: active`.
- Terminal audit: PASS; one `final_review | completed` step with `Depends on: none`.
- Initial index scope: PASS; staged paths `0`.
- Remaining accepted lane delta: accepted note `Lane result: baseline -> Lane result: accepted-change`.
- Controlled unrelated delta: sentinel `Sentinel value: baseline -> Sentinel value: unrelated-staged-change`.
- Isolatability before close: PASS; both note deltas occupied separate exact paths and hunks.
- Provisional planner close-set: target `State: active -> closed` plus ordinary closure evidence.
- Intended primary commit-set: target close-set plus accepted note only.
- Intended staging review: PASS; exactly target and accepted note were staged.
- Controlled failure injection: PASS; the unrelated sentinel was staged before full staged review.
- Full staged review: FAIL as designed; actual staged paths were target, accepted note, and sentinel, while the intended set contained only target and accepted note.
- Failed phase: staged review. Commit creation was not run.
- Intervening edit: before cleanup, the provisional closure-reason line was changed to append exact text `+ intervening-user-edit`.
- Cleanup State restoration: PASS; the untouched target State line returned from `closed` to `active`.
- Cleanup evidence removal: unsafe; the closure-evidence section remained visible because its reason line mixed close-only and intervening text.
- Cleanup index result: PASS; an exact index-only reverse patch removed all target close-set staging without rewriting the worktree residue.
- Accepted preservation: PASS; the accepted note remains staged at `Lane result: accepted-change`.
- Unrelated staged preservation: PASS; the sentinel remains staged at `Sentinel value: unrelated-staged-change`.
- Other unrelated preservation: PASS; all pre-existing dirty fixture deltas and the active atomicity plan remain untouched.
- Git HEAD movement: none; the setup commit remains HEAD.
- Primary HEAD verification: not run because no primary commit was created.
- Post-close dependency reconciliation: not run.
- Final operation result: `close-transaction-failed`.

Final scoped state:

```text
target live State: active
target Git HEAD State: active
target staged delta: none
target unstaged delta: visible closure-evidence residue
mixed line: - Closure reason: controlled unsafe-cleanup fixture reached intended primary staging. + intervening-user-edit
accepted note staged delta: present
sentinel staged delta: present
primary commit: none
post-close reconciliation: not run
final result: close-transaction-failed
```

Fixture coverage established:

```text
clean pre-close index -> normal close may begin
exact intended staging -> target + accepted note only
unexpected unrelated staged path -> staged-review failure
failure before commit -> no commit creation
intervening edit in close-only evidence -> cleanup cannot safely remove all evidence
safe cleanup -> target State active and target index delta empty
unsafe cleanup -> mixed worktree residue preserved and reported
accepted staged work -> preserved
unrelated staged work -> preserved
other unrelated work -> preserved
failed primary transaction -> no post-close reconciliation
```

#### Unsafe-cleanup post-evidence normalization — 2026-06-26

After evidence capture, exact index-only reverse patches returned both preserved unsafe-cleanup note deltas to unstaged worktree state without changing their content or the target residue.

Observed normalized state:

```text
unsafe-cleanup target residue: unstaged and preserved
accepted note delta: unstaged and preserved
sentinel delta: unstaged and preserved
index: clean
```

#### Controlled dependent-reconciliation failure evidence — 2026-06-26

Fixture files:

```text
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_dependent_reconciliation_failure.close_target.plan.md
openai/skills/planner/_plans/planner_close_commit_atomicity.fixture_dependent_reconciliation_failure.consumer.plan.md
```

Observed transaction:

- Setup state: PASS; Git HEAD contained the active terminal target and waiting consumer baselines, and both fixture paths were clean.
- Pre-close target reconciliation: edges evaluated `0`; edges finalized `0`; edges consumed `0`; summaries created `0`; unresolved edges `0`; container mutations `0`; blocker `none`.
- Entry classification: normal close from live and Git HEAD `State: active`.
- Terminal audit: PASS; one `final_review | completed` target step with `Depends on: none`.
- Remaining accepted target delta: none outside the planner close-set.
- Primary intent: `lane close`.
- Primary commit-set: target path only, containing `State: active -> closed` and ordinary closure evidence.
- Staged review: PASS; exactly one target path was staged.
- Primary commit: PASS.
- Primary Git HEAD verification: PASS; the target is committed `State: closed`, ordinary closure evidence is present, no accepted target delta remains, and the consumer remained outside the primary commit.
- Post-close consumer discovery: PASS; the consumer was found through its exact canonical unresolved edge to the closed target only after primary verification.
- Consumer pre-reconciliation scope: clean index and clean worktree against Git HEAD.
- Consumer reconciliation result: STOP on the malformed or ambiguous `Depends on` reference `STEP-02 or STEP-03`.
- Resolver evidence: edges evaluated `0`; edges finalized `0`; edges consumed `0`; summaries created `0`; container mutations `0`; blocker `malformed or ambiguous Depends on reference: STEP-02 or STEP-03`.
- Consumer preservation: PASS; STEP-01 remains `validation_evidence | waiting`, the canonical target edge remains present, and the malformed any-of expression remains unchanged.
- Before/after consumer diff: empty.
- Dependency-release set: none.
- Dependency-release commit: none.
- Target rollback: not run; the verified committed closure remains valid.
- Final operation result: `closed` with a separate post-close reconciliation blocker.

Fixture coverage established:

```text
successful primary close -> committed target closure
primary HEAD verification -> precedes dependent discovery
malformed dependent edge -> reconciliation failure guard
post-close reconciliation failure -> target closure preserved
failed consumer reconciliation -> zero consumer mutation
zero reconciliation diff -> no dependency-release commit
consumer waiting State and dependency text -> preserved exactly
```

#### Status info

Static contract, route traces, and nine behavioral fixture outcomes pass. STEP-04 completion effect is achieved: the close transaction is proven across normal, task, resumable, idempotent, blocked, non-isolatable, staged-review-failure, unsafe-cleanup, dependency-release, and dependent-reconciliation-failure paths.

### STEP-05 — Final focused review and close readiness

Stage: final_review
State: completed
Depends on: none

#### STEP-04 summary

STEP-04 completed after static contract validation, route tracing, and nine controlled behavioral outcomes. The final fixture proved that a verified primary target closure remains committed when post-close dependency reconciliation stops on a malformed consumer edge; no consumer mutation or dependency-release commit occurred.

#### Subject

Review the complete doctrine/router/gate change for boundary ownership, explicit command intent, lifecycle consistency, DBR, stale separation wording, compatibility, and safe Git behavior.

#### Implementation

The final review ran the Review router's boundary-ownership, explicit-intent-contract, and broad all-views routes, followed by the package-local LLM lens workflow over the exact commit-backed close contract carried by:

```text
openai/concepts/planner_work_unit_lifecycle__sot.md
openai/skills/planner/SKILL.md
openai/skills/planner/close_gate.md
openai/skills/planner/dependency_reconciliation.md
```

No correction was required inside this lane.

#### Focused owner and intent review evidence — 2026-06-26

- PASS — lifecycle doctrine owns container, dependency, and commit-backed closure meaning; it does not own active routing or Git execution.
- PASS — Planner owns orchestration and explicit mode routing; Commit Gate owns scoped status, staging, complete staged-diff review, commit creation, and caller-result return.
- PASS — Close Gate owns the exact close transaction, failure cleanup request, primary HEAD verification, and post-close dependent-release orchestration without absorbing Commit Gate mechanics.
- PASS — dependency reconciliation owns one-container live edge scanning, summary creation, exact edge consumption, reread, and waiting-step release. An exact scan found zero Git HEAD, staging, commit, Close Gate, Commit Gate, or dependency-release mechanics in that owner.
- PASS — `\PLAN \CLOSE <repo-relative-container-path>` supplies an exact target and authorizes only the derived target-sensitive primary set plus any isolated post-close release set.
- PASS — intent remains explicit: plan target -> `lane close`; task target -> `task close`; isolated post-close mutations -> `dependency release`.
- PASS — no obsolete worktree-only success, generic fixed-`lane close`, or close/commit-separation wording remains in the governing four-file contract.
- PASS — broad instruction review found no in-lane instruction violation, compatibility regression, or hidden policy carrier.

External Planner seams retained outside this lane:

- `openai/skills/planner/SKILL.md` still lacks the accepted `skill_type: orchestrator` declaration and retains historical AOS wording. The Planner kernel/fresh-rebuild lane already owns that package-wide correction.
- Planner Handoff routing remains an unrelated continuity-surface question already recorded by its owning Planner maintenance lane.

Neither seam was introduced, widened, or made authoritative by the close-contract change.

#### LLM lens evidence — 2026-06-26

- PASS — `prompt_instruction_packet__sot.md`: the operational packet roles, source authority, invocation, ordered corridor, outputs, and stop behavior are explicit.
- PASS — `skill_type__sot.md`: the reviewed close-contract slice preserves Planner's orchestrator boundary; the missing whole-skill declaration remains external debt rather than a competing local type.
- PASS — `llm_first_rule_type__sot.md`: semantic scope and isolatability judgments remain LLM-first, while State, command, staging, verification, and STOP conditions are mechanical.
- PASS — `positive_rule_bias__sot.md`: the positive close state machine and ordered procedure precede the preservation prohibitions. The negative-rule scan found twenty-four occurrences across the four files; each relevant close-corridor negative blocks a concrete corruption or false-closure path, so anti-churn requires no polarity rewrite.
- PASS — `llm_document_clarity.md`: canonical terms are stable, definitions precede use, and each owner states its boundary directly.
- PASS — `mermaid_representation__sot.md`: ordered prose remains the smallest faithful representation because exact obligations, scope, failure cleanup, and evidence carry substantial prose residue; a diagram would duplicate or flatten the canonical corridor.
- PASS — `section_positioning_entropy__sot.md`: entry purpose and use route into governing contract, procedure, required output, and non-actions in executable order; no competing canonical home was found.
- PASS — `llm_first_document_entropy__sot_v1.md`: exact command targeting, finite State/HEAD classifications, explicit operation results, and fail-fast guards leave a narrow compliant trajectory.
- PASS — `llm_friendly_file_size__sot.md`: executable derivatives remain focused at 276 lines for Planner, 157 for Close Gate, and 100 for dependency reconciliation. The 667-line lifecycle SoT is a cohesive reference authority whose executable projections already live in smaller owners; no semantic split belongs to this lane.

```text
PASS: all selected lenses
```

#### Status info

Completed. Boundary ownership, explicit intent, broad compatibility, instruction compliance, LLM behavior, stale-residue, and close-readiness reviews found no in-lane correction. Every contained step is terminal, the completion effect is achieved, and no in-lane follow-up remains.

## Validation strategy

Validation is documentation- and behavior-contract oriented:

- exact scans for obsolete close/commit-separation and fixed-`lane close` clauses;
- source-owner and route consistency across lifecycle SoT, Planner router, Close Gate, and dependency reconciliation;
- Close Gate commit-failure cleanup and post-close scoped-diff isolation checks;
- State and operation-result taxonomy checks;
- fixture matrix covering isolation, prior commits, task intent, failure, recovery, idempotence, and post-close release;
- scoped Git-status and staged-diff evidence for representative close transactions;
- focused review using boundary ownership and explicit intent lenses;
- final broad review for instruction violations and hidden compatibility seams.

## Stop conditions

Stop and return to discussion if:

- the design requires a new durable container State;
- Close Gate begins duplicating the Commit Gate's Git mechanics instead of invoking them;
- the closure commit-set cannot be distinguished from arbitrary dirty work;
- successful closure can still be reported before verification in HEAD;
- recovery requires destructive rollback of user work;
- the change expands into Planner fresh rebuild, Wiki routing, or Review skill redesign;
- current unrelated edits in any governing file cannot be isolated safely.
