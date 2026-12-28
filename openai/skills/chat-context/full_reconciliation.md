# Full Reconciliation

Purpose: establish chat-agnostic continuity through the single applicable durable continuity owner.

Explicit invocation authorizes continuity updates under the selected owner's contract.

```text
resolve continuity owner and its durable artifacts before reconciliation:
    active Planner lane carrying this chat -> Planner
    otherwise -> Chat Context
apply Chat Context's continuity ownership boundary
resolve governing sources

delegate material-knowledge reconciliation to openai/skills/scope/SKILL.md:
    run openai/skills/chatgpt/history_review.md
        chat URL: current chat
        range: full history
        review purpose: recover material continuation knowledge
    reconcile findings, model-visible context, current user input and durable sources
    identify missing, stale or contradictory durable knowledge

reconcile recovered material knowledge through the selected owner only:
    Planner -> openai/skills/planner/SKILL.md (existing maintenance or handoff preflight)
    Chat Context -> SKILL.md; materialize or resume context.md only when needed
    if the owner is already executing, use its current corridor rather than re-enter it

verify the resulting durable artifacts against recovered material knowledge
    require semantic preservation, consistent authority and realizable continuation

result = verified only if:
    history coverage is complete
    required durable updates are verified
    no unresolved material preservation or continuity-ownership gap remains
else: result = incomplete

report result, changed artifacts and unresolved gaps
```
