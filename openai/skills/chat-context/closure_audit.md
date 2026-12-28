# Chat Closure Audit

Use before treating the current chat as complete. Context disposition may also be assessed independently.

## Context deletion readiness

Chat Context preserves working continuity, not audit history.

Assess disposition from the complete subject context (active or retired), current maintained owners and independent semantic need. Verify unfinished work is resolved or transferred before deletion, unique future-useful or uncommitted state is preserved, and inbound references are classified by actual functional dependency rather than their existence alone.

```text
if no subject context: disposition = none
elif ongoing work needs this context: disposition = retain active
elif concrete later resumption needs unique working state: disposition = retire
elif unresolved preservation gap, functional dependency or insufficient evidence:
    disposition = blocked; report exact reason
else: disposition = safe-to-delete

report disposition
apply a status change only when supported by the disposition and explicitly authorized
if disposition == safe-to-delete and user authorized deletion:
    repair or remove stale inbound references under their owners' contracts
    delete only the target context (and its empty subject directory if applicable)
    verify absence and reference integrity
```

## Current-chat closure

Run [history_review.md](../chatgpt/history_review.md) with the current chat URL and full-history range.

```text
review purpose: account for requested or accepted work and material changes made by this chat
    resolve each finding from later evidence of completion, transfer, abandonment, supersession or other conclusive closure
    inspect repo or tool state only to resolve a specific finding
    if a material change made by this chat exists only in the worktree or index and there is no accepted handoff or explicit decision to leave it there:
        record it as unresolved work even if validation passed
history audit = returned coverage
retain and report failure records and unresolved coverage

if matching Chat Context is active: run report-only \CONTEXT \REC
assess context disposition under Context deletion readiness above

clean all current-chat Local PowerShell purposes:
    dispose_subagent({})  # omit subagent
    require status=closed and remaining_subagents={}
    confirm get_sub_agents({}) returns an empty map

chat is complete only when the history audit is complete, work and material-knowledge gaps are resolved, disposition is not blocked, and all consoles are clean
```

Lead the audit report with **Ready to close** or **Closure incomplete**. Put blockers and other findings that need the user's attention in bullets directly below the verdict. For each, name the affected work, its current state, and any decision or action needed. Then report history coverage, remaining material-knowledge gaps, context disposition, and console cleanup.
