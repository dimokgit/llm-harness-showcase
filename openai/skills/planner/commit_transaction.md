---
artifact_role: planner_commit_transaction
owner_skill: openai/skills/planner/SKILL.md
status: active
---

# Planner Commit Transaction

## Purpose

Commit one exact Planner-supplied intended change without owning command, lane, or closure semantics.

## Required input

- exact commit intent;
- exact intended file or fragment scope.

## Git tool boundary

All Git work for a Planner commit transaction uses the Local Git tool surface only: scoped state and diff inspection, staging, complete diff or candidate review, commit, HEAD verification, and transaction-owned index cleanup.

Do not invoke PowerShell, cmd, shell `git`, or another execution surface for Git work unless the user explicitly requests PowerShell for that commit operation.

If a required Local Git capability is missing, unavailable, or cannot safely express the intended file or fragment operation, stop and report the exact capability gap and next safe action. Missing Local Git functionality is a blocker, not authorization to reconstruct the operation with PowerShell or shell choreography.

## Procedure

```text
commit the exact intended change:
    inspect scoped Git state with Local Git
    use Local Git tool metadata to select the safest suitable Local Git workflow
    stage only the intended files or fragments when staging is needed
    review the complete commit diff or commit candidate
    commit the reviewed change with Local Git
    verify the resulting commit and intended scope with Local Git

    on success (verified commit and exact intended scope):
        report the commit message and exact committed paths
        global_status = Local_Git.git_status(repo_path=<repository root>, paths omitted)
        if global_status check fails or is unavailable:
            prominently emit "⚠️ POST-COMMIT STAGING UNKNOWN — global Git index status could not be verified"
            do not report the index as clean
        else if global_status.staged_path_count > 0:
            prominently emit "⚠️ STAGING NOT EMPTY AFTER COMMIT — {staged_path_count} files still staged"
        else:
            emit no post-commit staging warning
        # Never change the remaining index: this is observation and reporting only.

    on definite no-commit failure or verified unchanged HEAD:
        if this transaction changed the index:
            restore only the transaction-owned index delta using Local Git
            if safe Local Git cleanup is unavailable:
                leave the residue visible and report the blocker
        stop
        report the exact failure, cleanup result, residue, and next safe action

    on uncertain commit existence:
        perform no further Git write
        report the exact uncertainty and live Local Git evidence
        stop
```
