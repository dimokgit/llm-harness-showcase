---
artifact_role: planner_close_gate
owner_skill: openai/skills/planner/SKILL.md
status: active
---

# Planner Close Gate

## Purpose

Define how `\PLAN \CLOSE <repo-relative-container-path>` closes and commits one exact plan or task container, including recovery from a worktree-only or index-only closed state.

This file is the detailed close-mode procedure for `openai/skills/planner/SKILL.md`. The main `SKILL.md` remains the Planner entrypoint and mode router.

## Use When

Use only for an explicit `\PLAN \CLOSE <repo-relative-container-path>` invocation.

Use `\PLAN \NEXT` for audit-only close readiness, blocker routing, or next-action selection. Use standalone `\COMMIT` when staging and commit are requested independently of container closure.

## Governing Contract

`openai/concepts/planner_work_unit_lifecycle__sot.md` owns container and close meaning, including heading topology, close preconditions, target-kind close sections, commit-backed success, and failure-safety invariants. This gate validates, writes, and verifies the SoT-owned plan or task close section by reference.

For close-section content, resolve the target kind and consult **only** the canonical SoT section `## Plan close sections` or `## Task close section` by heading before validating, creating, or repairing the close section. Stop the affected close operation if that exact section is unavailable or conflicts with the target. The required information classes remain in the SoT; this gate owns executable close checks and does not mirror that schema. No full-document SoT read is a routine close prerequisite.

`openai/skills/planner/SKILL.md` owns command activation, mutation authorization, the `## Mutation invariants` checks, and the universal Planner continuation and receipt. This file owns the ordered close transaction for one exact target: eligibility evaluation, primary, integrity-repair, and dependency-release scope derivation, close-only mutation and cleanup, HEAD verification, post-close dependency reconciliation, and the close-mode operation result.

`openai/skills/planner/commit_transaction.md` owns every Git operation that is part of a commit transaction, including tool selection, staging, diff review, commit, HEAD verification, and transaction-owned index cleanup. Its Local-Git-only tool boundary governs this gate. Close Gate supplies exact commit intent and scope; it does not invent alternate Git mechanics or shell fallbacks.

Required input and authorization:

- one exact repo-relative plan or task path;
- `\PLAN \CLOSE` authorizes dependency reconciliation for the exact target and any post-close dependent containers discovered by this gate, the target-sensitive primary close commit, the bounded close-integrity repair corridor below and any separate integrity-repair commit it derives, and any exact dependency-release commit derived by this gate.

`blocked-not-closed` and `close-transaction-failed` are operation results, not container State or disposition fields.

## Close-Integrity Repair Corridor

This corridor is part of the same `\PLAN \CLOSE` transaction. Use it only when primary close-set formation or independent primary-HEAD verification proves that closure cannot be complete and truthful without an exact correction to the already-accepted lane result.

An admissible repair is limited to:

- the exact target plan/task close State or close evidence; and/or
- an exact test or validation artifact already required by the accepted lane result or its established validation contract.

The failed close or verification predicate plus existing accepted-lane authority must determine the correction. This corridor does not authorize a new subject decision, a new implementation decision, a production/product behavior change, speculative test coverage, unrelated cleanup, or any correction whose necessity is not established by that evidence.

For every repair:

1. Derive the exact required paths and hunks from the failed predicate. Preserve all unrelated worktree and index dirt.
2. Require safe isolation and focused validation of the correction before it enters a commit set. If isolation or validation cannot establish the correction safely, stop with `blocked-not-closed` before a primary commit or `close-transaction-failed` after one; do not widen the repair.
3. For any plan/task mutation, satisfy `SKILL.md`'s `## Mutation invariants` (pre-write authority and post-write reconciliation/hook) before later Git work.
4. Before a primary close commit exists, apply the validated correction and then rerun steps 11–16 so the corrected accepted-lane delta is reviewed inside the one normal primary closure commit-set.
5. After the primary close commit has succeeded, preserve it exactly: do not amend, rewrite, replace, or manufacture another primary close commit. Route the isolated repair through `openai/skills/planner/commit_transaction.md` as a separate ordinary Planner commit with intent `close integrity repair` and exact repair scope.
6. After a post-primary repair commit succeeds, rerun the complete primary HEAD verification in step 23 against the resulting HEAD. Continue to step 25 and dependent reconciliation only after that verification passes. If repair-commit success is uncertain, obey the shared helper's uncertain-commit stop rule and perform no further Git write.

## Close Procedure

1. Resolve the explicitly named repo-relative path as one readable plan or task container and inspect the same exact path in Git HEAD.
2. Run `openai/skills/planner/dependency_reconciliation.md` on the target container before adjacent-artifact, terminal-step, Git-status, or close-set audit.
3. When dependency reconciliation completes, reread the reconciled target, refresh its Git HEAD state, and require the live target to satisfy the lifecycle-owned heading topology before any later close check. On failure, stop before terminal-step, Git-status, commit-set, or post-close work and return `blocked-not-closed`, or `already-closed` with an integrity blocker when Git HEAD already contains committed closure.
4. When dependency reconciliation stops on a failure guard:
   - report the exact failure result produced by `dependency_reconciliation.md`;
   - do not continue to terminal-step, Git-status, commit-set, or post-close dependent-release work;
   - route the exact bounded correction or resolver-reported blocker as the next planner action;
   - return `blocked-not-closed` when Git HEAD lacks committed closure;
   - when Git HEAD already contains committed closure, preserve it and report `already-closed` with the exact integrity blocker.
5. When dependency reconciliation completes with one or more unresolved edges:
   - report the unresolved-edge sequence without reshaping it;
   - route the first unresolved edge as the exact next planner action;
   - retain every remaining unresolved edge as a blocker;
   - do not continue to terminal-step, Git-status, commit-set, or post-close dependent-release work;
   - return `blocked-not-closed` when Git HEAD lacks committed closure;
   - when Git HEAD already contains committed closure, preserve it and report `already-closed` with the exact integrity blocker.
6. Classify the live target State first; Git HEAD supplies historical baseline and commit evidence, not close eligibility:
   - active close candidate: live target is `State: active`, regardless of whether Git HEAD contains an older committed closure;
   - closed/uncommitted candidate: live target is `State: closed` and Git HEAD lacks committed closure;
   - closed/committed candidate: live target is `State: closed` and Git HEAD contains `State: closed` plus the required target-kind closure evidence;
   - contradiction: another State/HEAD combination matches none of these candidates.
7. On relationship contradiction, stop without mutation and report the exact live-versus-HEAD conflict. Return `already-closed` with an integrity blocker when Git HEAD contains committed closure; otherwise return `blocked-not-closed`. Do not overwrite local work or create another close commit.
8. Identify linked task or note artifacts required by the target's local contract.
9. Validate that the container contains at least one step and every contained step is terminal:
   - `State: completed`, or
   - `State: cancelled` with ordinary partial-work evidence.
   For a plan target:
   - validate the SoT-owned `## Close readiness` section and require it to agree with the terminal, dependency, validation, documentation, and remaining-lane evidence;
   - for an active close candidate whose `## Planning mode` declares `Agile.` and that has no nonterminal plan-level work unit, apply `openai/skills/planner/agile_plan_mode.md` before accepting Close readiness:
      - on `objective_satisfied`, derive or refresh `## Close readiness` from that result, satisfy `SKILL.md`'s `## Mutation invariants` for any mutation, and continue;
      - on `objective_superseded`, require Agile Gate's independently supported user-authorized supersession, verified current successor, terminal cancelled/completed partial-work evidence, and full transfer of remaining work. Derive or refresh `## Close readiness` with the exact successor and unimplemented-work caveat; satisfy `SKILL.md`'s `## Mutation invariants` for any mutation and continue. Do not claim the retired objective was achieved or the successor closed;
      - on a returned current or next work unit, use the returned live plan, refresh `## Close readiness`, satisfy `SKILL.md`'s `## Mutation invariants` for any mutation, return `blocked-not-closed`, and stop before Git-status or commit-set work;
      - on `BLOCKED`, return `blocked-not-closed` with the exact gate result and stop before Git-status or commit-set work;
   - for a closed/uncommitted or closed/committed candidate whose terminal `## Planning mode` declares `Agile.`, do not rerun progression against the closed target; require a recovery contract accepted by Agile Plan Mode and retained terminal `## Close readiness` to identify the prior `objective_satisfied | objective_superseded` result. For supersession, verify that the recorded user authority, successor, transferred scope, and unimplemented-work caveat remain coherent. Missing or conflicting evidence is an integrity blocker.
10. When the contained-step or plan-objective audit fails:
    - for an active close candidate, return `blocked-not-closed`;
    - for a closed/uncommitted candidate, return `close-transaction-failed`;
    - for a closed/committed candidate, preserve committed closure and report `already-closed` with the exact integrity blocker;
    - do not continue to Git-status, commit-set, or post-close dependent-release work.
11. Run scoped Git status and diff inspection. Derive separately:
    - the complete accepted lane result, including portions already present in Git HEAD;
    - the planner close-set: target `State: closed`, required linked-artifact finalization, and the required target-kind closure evidence;
    - the remaining accepted lane delta outside Git HEAD;
    - the primary closure commit-set: remaining accepted lane delta plus the planner close-set members not already present in Git HEAD.
12. Exclude changes already present in Git HEAD and unrelated dirty files or hunks from the primary closure commit-set.
13. Finalize the target entry classification only after delta derivation:
    - normal close: active close candidate;
    - resumable incomplete close: closed/uncommitted candidate;
    - already closed: closed/committed candidate with no remaining accepted lane delta;
    - contradiction: closed/committed candidate with remaining accepted lane delta, or any other unexplained condition.
14. On final contradiction, stop without mutation and report the exact State/HEAD/delta conflict. Return `already-closed` with an integrity blocker when Git HEAD contains committed closure; otherwise return `blocked-not-closed`. Do not overwrite local work or create another close commit.

Documentation reconciliation prerequisite before step 15:

```text
use `openai/skills/scope/SKILL.md` to check whether the complete accepted lane
result for <container_being_closed> requires any other maintained document to
be updated, created, or linked

do not treat the target or linked planner close-set as additional document work

if Scope finds required document work or cannot complete the analysis:
    stop before State mutation, staging, or commit
    report Scope's exact result, including exact proposed amendments with reasons or the analysis blocker
    do not apply proposed document changes during this close invocation
    return:
        normal close               -> blocked-not-closed
        resumable incomplete close -> close-transaction-failed
        already closed             -> already-closed

continue close
```

15. For an already-closed target, create no empty primary commit, skip steps 16–25, and continue at step 26 for the idempotent post-close reconciliation corridor.
16. For a normal or resumable close, validate path and hunk isolatability, focused validation evidence, and index scope before changing an active target to `closed` or retrying prior close writes. If close-set formation or this prerequisite review proves that an eligible integrity correction is required, apply the Close-Integrity Repair Corridor before the State transition; after a successful repair, restart at step 11 with fresh scoped Git evidence.
17. If a normal close prerequisite is not ready, report `blocked-not-closed` without changing State, staging, or committing.
18. If a resumable incomplete transaction cannot be isolated or validated, report `close-transaction-failed` with the exact failed phase and current Git state.
19. Apply the validated planner close-set:
    - for a normal plan close, change `State: active -> closed`, retain terminal `## Close readiness`, and add plan `## Closure evidence` under the SoT-owned contract. On `objective_superseded`, explicitly record authorized retirement, exact successor, transferred unfinished work, and that cancelled implementation was not completed;
    - for a normal task close, change `State: active -> closed` and add task `## Closure evidence` under the SoT-owned contract;
    - for a resumable incomplete close, keep `State: closed` and add only the missing SoT-owned target-kind close section or evidence.
20. Apply `openai/skills/planner/commit_transaction.md` with the target-sensitive primary commit intent and the exact primary closure commit-set.
21. When the helper fails before a commit can have been created or establishes that HEAD did not advance:
    - accept the helper's Local-Git-only transaction cleanup result; Close Gate performs no additional Git staging, unstaging, index repair, or shell fallback;
    - set the target to `State: active`;
    - for a plan target, restore `## Close readiness` to truthful active-plan evidence and remove safely isolatable `## Closure evidence`;
    - remove every other safely isolatable close-only evidence or linked-artifact finalization change from the worktree;
    - preserve accepted lane changes, unrelated worktree changes, and unrelated staged entries;
    - leave any non-isolatable close-only residue visible and report it rather than overwriting intervening work;
    - report `close-transaction-failed` with the exact helper failure, helper cleanup result, and residue.
22. When the helper cannot establish success and a commit may exist, perform no rollback, retry, unstage, cleanup mutation, dependency reconciliation, or further Git write. Inspect and report live HEAD, index, worktree, target State, and closure evidence through the Local Git tool boundary, then stop with `close-transaction-failed`.
23. After the helper reports primary commit success, verify in Git HEAD:
    - the exact target has `State: closed`;
    - the target conforms to the lifecycle heading topology;
    - the exact SoT-owned target-kind close section is present and internally consistent;
    - for a plan target, terminal `## Close readiness` and plan `## Closure evidence` are mutually consistent;
    - for a plan whose terminal `## Planning mode` declares `Agile.`, an accepted Agile recovery contract is present and terminal `## Close readiness` identifies the prior `objective_satisfied | objective_superseded` result. For supersession, the authoritative transfer, successor identity, truthful cancelled-work evidence, and lack of unassigned old-plan work agree with `## Closure evidence`;
    - the complete accepted lane result is present across the resulting history;
    - no required accepted lane delta remains outside Git HEAD.
24. If primary HEAD verification fails after reported commit success, classify the exact failed predicate against the Close-Integrity Repair Corridor. When it is eligible, apply the post-primary repair path without changing or replacing the primary close commit, then rerun step 23 against the resulting HEAD. When it is not eligible, or the corridor cannot isolate or validate the correction, report `close-transaction-failed` with the exact live/HEAD/index contradiction and stop without dependent reconciliation. Do not roll back the committed primary close state.
25. Once primary HEAD verification succeeds, the target closure is valid and is not rolled back by later dependent-reconciliation failure.
26. Discover every container with a canonical unresolved `Depends on` edge to the exact closed target.
27. For each discovered container, capture its scoped status and diff before reconciliation, invoke `dependency_reconciliation.md` normally, then capture the scoped status and diff again.
28. Derive the exact net reconciliation diff from those before/after snapshots. Exclude all pre-existing and unrelated changes; do not require the resolver to emit commit metadata or a mutation manifest.
29. When an affected file already contains unrelated changes, isolate only the reconciliation hunks. If safe isolation is impossible, leave that file uncommitted and report the exact post-close blocker.
30. Aggregate every safely isolated reconciliation diff into one optional `dependency release` set. If non-empty, apply `openai/skills/planner/commit_transaction.md` with intent `dependency release` and that exact isolated set.
31. A post-close reconciliation or dependency-release helper failure does not invalidate the already verified target closure. Stop further Git writes when success cannot be established and report every affected container, ordinary reconciliation result, isolated diff or isolation blocker, helper result, and remaining blocker.
32. Report `closed` only after primary HEAD verification. Report `already-closed` only when committed closure was present before this invocation; include any integrity blocker that caused an early stop.

## Required Output

Always report:

- exact target container path;
- final target classification when reached, and operation result;
- target State transition, or unchanged State;
- closure reason and remaining-work outcome when closure evidence exists;
- primary close commit and resulting Git HEAD, or `none`;
- dependency-release commit and affected containers, or `none`.

For `closed` or `already-closed`, report a compact gate ledger covering every
applicable close gate:

- heading topology and dependency reconciliation;
- contained-step terminal audit;
- Agile objective progression or retained `objective_satisfied | objective_superseded` evidence for a conforming plan target, including independently proven transfer for supersession;
- complete accepted lane and remaining-delta audit;
- Scope documentation reconciliation;
- planner close-set and primary commit-set isolation;
- shared commit helper result and primary HEAD verification;
- post-close dependency reconciliation;
- validation and live/manual checks.

Each ledger entry reports `PASS | N/A | WARN | BLOCKED | FAIL` plus one
concrete evidence value or reference. Report detailed evidence for every
non-`PASS` and non-`N/A` result.

For `blocked-not-closed`, `close-transaction-failed`, or `already-closed`
with an integrity blocker, report:

- failed phase or gate;
- exact failure reason and supporting evidence;
- exact next planner action;
- live target, Git HEAD, index, and worktree state needed to establish safety;
- exact shared commit helper failure when a commit was attempted;
- cleanup result and visible residue when cleanup was applicable;
- affected paths, containers, or commit references.

When dependency reconciliation fails or returns unresolved edges, preserve its
exact result in the failure report. When it succeeds, summarize it in the gate
ledger.

When post-close reconciliation fails after verified primary closure, report the
target as closed and identify the remaining post-close blocker separately.

Failure guard:
If `openai/skills/planner/commit_transaction.md` is missing or unreadable when commit work is required, STOP and report the failure.

Traceability: output *this* file name to the chat.
