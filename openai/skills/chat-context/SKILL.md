---
name: chat-context
description: >
  Preserve and resume material working context for the current chat_subject across
  turns and fresh chats, and audit the current chat for unfinished work before closure.
  Use when explicitly requested, before closing a chat, or proactively when losing
  accumulated state would materially harm continuation.
skill_type: mode
---

# Chat Context

Use the current `chat_subject` as subject identity.

## Continuity ownership

An active Planner lane carrying this chat is the sole durable continuity owner. Do not activate, resume, maintain, or anchor a parallel subject `context.md`. If such a context is already active when adopting or resuming the lane, preserve its unique material knowledge through Planner and verify preservation before explicitly authorized retirement. Until resolved, report the ownership conflict and stop ordinary lane continuation or handoff; preservation and report-only audit work remain available.

Literal `\CONTEXT`: if an active Planner lane carries this chat, report that Planner owns continuity; otherwise activate Chat Context for the current `chat_subject`, materializing or resuming subject continuity under this skill.

Literal `\CONTEXT \REC` audits the already-active subject context without closing the chat. Delegate the bounded material-knowledge analysis to `openai/skills/scope/SKILL.md`: compare the complete `context.md` against current maintained sources and report any future-useful knowledge not yet preserved by its authoritative owner, with exact target paths and material caveats. If no matching active context exists, report that condition instead. This reconciliation is report-only: it identifies knowledge-promotion gaps, not context cleanup. Do not patch, stage, commit, retire context, or perform chat-closure cleanup. Ordinary context updates do not trigger it.

Literal `\CONTEXT \PRUNE`: when Chat Context owns continuity, read and execute [prune.md](prune.md) in full; otherwise report the owner without mutation.

Literal `\CONTEXT \FULL`: read and execute [full_reconciliation.md](full_reconciliation.md) in full without activating Chat Context in an active Planner lane.

When Chat Context owns continuity and the matching subject context is `active`, reconcile material turn changes into its existing Settled / Open / Next state. Prefer updating existing meaning over appending dated execution narratives; retain unique future-useful evidence and its caveats until its authoritative owner preserves it or an explicit `\CONTEXT \PRUNE` safely consolidates it. Ordinary persistence is non-destructive and is not a patch. Explicit retirement ends that persistence.

## Settled-state anchor

While Chat Context owns continuity and the matching subject `context.md` is active, **read its current contents at the beginning of each turn**, before substantive reasoning. Context is a working input to decisions, not merely a file updated after them.

Keep the governing state near the beginning of `context.md` in one canonical place:

```markdown
## Settled
### Goal
### Decisions
### Invariants

## Open
## Next
```

`Settled` contains only established goals, user-approved choices and binding constraints; omit empty subsections rather than inventing facts. `Open` distinguishes unresolved choices and hypotheses. `Next` identifies the current work frontier. Supporting evidence or history can follow, but must not create competing active versions of settled meaning. These headings describe state, not a new workflow owner or a source of authority above the user or governing files.

**At the start of every visible response while Chat Context owns active subject continuity**, after any required chat-identity or runtime headers, restate a **compact Context anchor**: the settled goal, decisions and invariants material to the current turn, plus the next work frontier if one exists. Summarize rather than copy the whole context. This is a user-visible reminder *and* the premise for subsequent reasoning; check the proposed answer against it before sending. If the source cannot be read, report the limitation rather than claim an anchor or proceed as though settled state was verified.

When new evidence or an explicit user correction changes the settled state, resolve the conflict under the existing authority rules and **revise the canonical statement in place**. Move superseded interpretations out of active state; preserve history only when it helps continuation and label it non-governing. Never silently elevate proposals, predictions or old assistant conclusions to settled decisions. The latest user instruction and governing sources remain stronger than the context snapshot.

```text
root = openai/_chat_context/<chat_subject>/

if materializing subject continuity:
    write root/context.md
    optionally write root/synthesis.md

if a composing workflow requests only a disposable child:
    materialize only that child beneath root

if closing current chat:
    run openai/skills/chat-context/closure_audit.md
```

Subject `context.md` keeps the material state a fresh LLM needs to continue correctly, not the transcript. Keep:

```text
chat_subject: <exact subject>
chat_context_status: active | retired
```

plus whatever semantic content materially helps continuation.

Subject contexts start `active`; explicit retirement makes them `retired`; explicit resumption makes them `active` again.

Use `synthesis.md` only when a coherent standalone current synthesis is useful. Synthesis means integration, not compression; preserve materially important content.

Prefer a clearly matching existing context over creating a duplicate.

A composing workflow owns its disposable child's contents and lifecycle; Chat Context owns only materialization.

User decisions, maintained sources, and current evidence outrank materialized context. Other workflows retain their own semantics and authority.

## End-of-work disposition

Use the context disposition check in [closure_audit.md](closure_audit.md) for closure or an independent disposition assessment.
