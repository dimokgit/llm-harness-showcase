---
name: handoff
description: >
  Perform one-way fresh-chat transfer for \HANDOFF by default. Use \HANDOFF \PROMPT for prompt-only transport.
  Also use for requests to continue in a fresh chat or package current state as transfer text.
argument-hint: "Describe the subject or lane to hand off, for example: current chat, active repo lane, meeting subject, or named project."

---

# Handoff

## Authority and bounded job

`openai/skills/handoff/SKILL.md` owns generic handoff prompt composition, default one-way fresh-chat transfer execution, and explicit prompt-only emission.

`openai/skills/planner/SKILL.md` owns planner-lane preflight and the exact Planner continuation/receipt content. Planner returns here for generic handoff composition and the selected terminal mode.

This skill covers handoffs with or without a repo, active plan, or durable artifacts. Default `\HANDOFF` creates one fresh destination, submits the composed continuation prompt exactly once, and returns its canonical destination URL to the source chat. That destination is the user-facing Handoff result: ownership passes to the user when transfer succeeds. `\HANDOFF \PROMPT` returns transport text only. Neither result is durable guidance, a plan, a commit record, or a substitute for required durable updates.

Bounded job: produce the minimum executable continuation prompt a fresh chat needs, then either execute the one-way transfer or emit only that prompt according to the literal command route, without inventing authority, state, validation, dirty work, or future transitions.

For rules, decisions, intent, and durable lane state, use:

```text
applicable governing instructions
    > authoritative durable source-owner and lane-state artifacts
    > chat-derived interpretation
    > handoff transport text
```

For current repo or tool facts, use:

```text
current verified observation
    > older factual snapshot in durable artifacts or chat
```

A current observation may correct stale facts. It may not override durable instructions, accepted decisions, or source ownership. Handoff transport text is never an authority.

## Activation gate

Resolve literal command routes before semantic activation:

- `\HANDOFF \JUNK` -> `junk_audit`; run `openai/skills/handoff/junk.md` and stop. Report-only; no prompt composition or transfer.
- `\HANDOFF \PROMPT <subject>` -> `prompt_only`; compose and emit the continuation prompt without creating a destination conversation.
- `\HANDOFF <subject>` -> `fresh_transfer`; compose the continuation prompt, then perform one-way fresh-chat transfer.
- Match `\JUNK` and `\PROMPT` before the default route.

Use this skill when at least one condition is true:

- the user invokes `\HANDOFF`;
- the user asks to continue in a fresh chat;
- the user asks for a handoff prompt, continuation prompt, transfer prompt, or restart prompt;
- the user asks to package the current state so another chat or agent can continue.

## Inputs and preconditions

Required inputs are:

- a handoff, fresh-chat, continuation, transfer, restart, or state-packaging request;
- the handoff subject and intended continuation audience;
- governing sources and durable artifacts available to the continuation;
- current verified observations when repo or tool state matters.

Resolve the subject's continuity owner under `openai/skills/chat-context/SKILL.md` (Continuity ownership) before selecting preflight. An active Planner lane is the sole owner; otherwise a matching active `context.md` owns continuity. Stop on an unresolved ownership conflict.

When Chat Context does not own continuity, Planner preflight is required when at least one condition is true:

- a plan exists for the subject;
- planner artifacts carry the active lane;
- the user asks to hand off a planner lane;
- future-critical lane state should be durable but exists only in chat;
- governing project rules require planner refresh before handoff.

A pending material update to an active Chat Context is not a Planner-preflight trigger.

## Run corridor

1. **Trigger**
   - Confirm the handoff or continuation request.
   - Resolve the subject and intended continuation audience.

2. **Classify**
   - Classify the handoff as generic, repo-lane, planner-lane, meeting-subject, or unknown.

3. **Resolve sources**
   - Resolve applicable governing instructions, subject source owners, the applicable durable continuity carrier, current verified observations, and chat-derived continuation context.
   - Apply the authority and factual-freshness rules above.
   - Do not guess missing files, tests, credentials, services, accounts, or repo state.
   - Stop before composition when a required source is unreadable, co-authoritative sources materially conflict, or the plan disagrees with current verified lane state.

4. **Delegate continuity preflight to the applicable owner**
   - Planner preflight when required: route through the `openai/skills/planner/SKILL.md` Handoff Gate. Read or verify the plan when project rules allow. Record future-critical planner state durably when allowed; otherwise identify it as chat-derived and non-durable. Receive the exact Planner user-facing continuation and universal receipt after Planner resolves current focus; do not reconstruct or rewrite either one.
   - Active Chat Context: delegate reconciliation of material continuation knowledge, including known pending updates, to `openai/skills/chat-context/SKILL.md` under its existing maintenance contract. Verify the resulting context and next work frontier before composition, including readback of any update. Return its exact context path and next action for transport.
   - Reuse verified reconciliation already performed by the applicable owner. The owner determines reconciliation depth under its existing contract; ordinary Handoff does not require FULL.
   - Without a required owner preflight, use the generic corridor; do not invent a plan or activate a context solely to produce a handoff.
   - Return here for generic prompt composition and the selected terminal mode. Stop before composition when failed preflight would make continuation misleading.

5. **Collect the transport delta**
   - Gather only non-recoverable continuation-critical state, source pointers, startup actions, real blockers, and the next executable action.
   - During every handoff, call ordinary per-chat Local PowerShell `get_sub_agents()` during transport collection. It reads the source chat's `chat_session_id` and complete `{purpose: sa-*}` `subagents` map without allocating a subagent or calling stock. An empty map means there are no source PowerShell subagents to transfer. Do not execute a command, start a console, or otherwise allocate a session merely to discover handoff state.
   - When `get_sub_agents()` reports a nonempty `subagents` map, carry the exact **source `chat_session_id`** as transient handoff state (not a single `sa-*` handle). Direct the receiving chat to discover/refresh the ordinary PowerShell tools if needed, check its own map is empty using nonallocating `get_sub_agents()`, and call `accept_sub_agents(source_chat_session_id="<source chat_session_id>")` **before any PowerShell command that could create a destination subagent**. A confirmed `status=accepted` atomically moves *all* purposes and stock agent IDs to the destination and revokes source ownership; subsequent commands select the intended purpose with `subagent` (omitted/null = `default`). Submitting the handoff prompt alone is not proof of acceptance. The source ID/map is valid only during the same live adapter/Proxy lifetime.
   - Never persist a live `chat_session_id`, `sa-*` agent ID, or session map in Planner state, notes, specs, or other durable guidance. When the source map is empty, omit PowerShell transfer instructions; never create or guess a purpose, ID, or session for handoff. If the destination is already occupied, the source is missing/empty or busy, or the transfer returns an error/uncertain outcome, do not claim ownership moved, merge maps, or blindly retry the non-idempotent `accept_sub_agents` call; surface the unresolved transfer for safe evaluation.
   - Do not restate standing global/project/plan/task instructions unless the user asks or the continuation would fail without them.
   - Treat paths, source identifiers, active-unit identifiers, and compact durability receipts as references when they identify state without reproducing instructions.
   - Use the exception only when the user asks or the continuation cannot access a recoverable source containing the required instruction. Then include only the minimum required subset.
   - Exclude recoverable durable instructions or state, shadow plans, speculative transitions, unrelated dirty work, and hidden uncertainty.

6. **Compose**
   - Produce the minimum executable continuation prompt.
   - When a nonempty PowerShell source map was observed, put the destination's `accept_sub_agents` prerequisite ahead of any PowerShell execution or session creation in the continuation prompt.
   - Include only relevant subject or objective, source paths, current state and completed work, scoped dirty work, blockers, exclusions, known risks, validation already run, validation still needed, next action, and material user constraints.
   - When the destination continues the current coherent subject, carry the exact current `chat_subject: <value>` unchanged in the continuation prompt.
   - For Chat Context-backed handoffs, reference the verified `context.md` and direct the destination to read it before continuing its next action. Keep generic handoffs without a durable continuity owner self-contained.

7. **Verify**
   - Check that recoverable global/project/plan/task instructions were not restated.
   - Reject false claims that durable artifacts were refreshed or verified.
   - Reject oversized plan copies, unsupported or precommitted transitions, stale observations presented as current, unrelated dirty work, invented facts, hidden uncertainty, and promises of background work or future delivery.
   - For a plan-backed handoff, reject both copied/paraphrased recoverable history **and new instructions derived from that history**. Every requested investigation, prerequisite, verification, or cleanup must follow the active work unit and governing specification; a historical source finding alone does not authorize another task or reopen a settled choice. Keep only non-recoverable facts needed for the next action, and preserve real blockers and authorization limits.
   - Confirm that a fresh chat can execute the next action without hidden context.
   - Keep Handoff one-way: do not send `Wake Up from`, do not add a return-to-source block, and do not import Two-Chat delegation semantics.

8. **Transfer or emit**
   - For `prompt_only`, emit the continuation prompt directly. Do not call `Local_Chrome.get_current_chat` or `Local_Chrome.create_fresh_chat_with_prompt`.
   - For `fresh_transfer`, call `Local_Chrome.get_current_chat`, then call `Local_Chrome.create_fresh_chat_with_prompt(text)` exactly once with the complete composed continuation prompt.
   - Accept transfer success only when the structured result contains a non-empty canonical `destination_url` and `submitted=true`. Bind the source terminal URL directly to that returned `destination_url`: emit the value verbatim as plain text and do not reconstruct, normalize, shorten, slug-rewrite, or retype any part of it. If the exact returned value cannot be carried forward, fail closed instead of inventing a URL. The successful destination is the user-facing Handoff result and ownership passes to the user; Handoff must not delete it as a temporary test resource. End the source chat with that exact destination URL and any required bounded durability / Planner receipt content; do not emit the continuation prompt itself in the source result.
   - Default transfer must fail closed: if `get_current_chat` or fresh-chat creation fails, remains ambiguous, or returns an invalid success shape, report that failure and stop. Never use a prompt-only fallback after a failed default transfer, and never blindly retry the non-idempotent fresh-chat operation.

## Results, acceptance, and escalation

For every `fresh_transfer` or `prompt_only` outcome (including escalation), emit one compact Handoff execution receipt in the source response, independent of `chat_log_level`. Report actual observed execution, including reused owner results, not intended actions. Use the existing owner evidence and tool results; do not run additional reconciliation or history collection merely to populate the receipt.

```yaml
handoff:
  owner: <Planner | Chat Context | none | unresolved>
  reconciliation: <ordinary | FULL | reused | not invoked | incomplete | unknown>
  history_review: <not invoked | observed result and coverage | unknown>
  durable_changes: <changed repo-relative paths and brief material changes | none | unknown>
  verification: <actual durable verification result | not applicable | unknown>
  transport: <submitted | prompt only | not attempted | failed | uncertain>
  outcome: <completed | escalated>
```

Preserve material failures and coverage limitations; distinguish a reported owner result from independently verified evidence. For reused reconciliation, identify its depth when known. `submitted` confirms dispatch only, not destination execution or PowerShell acceptance. Keep the existing Planner continuation/receipt and escalation details unchanged, and the successful canonical destination URL verbatim as plain text. The execution receipt is source-side reporting, not part of the continuation prompt or a durable artifact. `junk_audit` retains its own report-only result.

Terminal outcomes:

- `completed` + `fresh_transfer` — one user-facing destination exists, the continuation prompt was submitted exactly once, ownership has passed to the user, and the source result reproduces the returned canonical `destination_url` verbatim plus any required bounded durability / Planner receipt content;
- `completed` + `prompt_only` — emit the executable continuation prompt and any applicable bounded preflight/durability receipt; when Planner preflight ran, preserve its exact continuation/receipt content unchanged;
- `escalated` — emit a receipt and no misleading success claim when a required-source, preflight, current-chat, or fresh-transfer blocker prevents safe continuation.

Do not use `no_change`; the handoff subject source does not define it as an operational result.

Use this escalation receipt:

```yaml
outcome: escalated
handoff_type: <type>
blocked_source: <path or unresolved source class>
blocker: <missing | conflicting | unreadable | insufficient durable state>
continuation_impact: <why a fresh chat cannot safely proceed>
required_action: <specific source resolution or durable update>
```

A non-critical information gap remains visible in otherwise executable transport. It does not become invented state or automatic escalation.

A completed handoff is accepted only when:

- generic Handoff owns continuation-prompt composition plus the selected `fresh_transfer | prompt_only` terminal mode;
- required preflight is delegated to the applicable exclusive continuity owner before composition;
- successful Planner preflight returns exact continuation and universal-receipt content that Handoff consumes unchanged in the continuation transport;
- durable instructions and state are referenced rather than restated;
- transport text contains only the continuation-critical delta;
- every handoff uses nonallocating ordinary per-chat Local PowerShell `get_sub_agents()`; an empty source `subagents` map carries no PowerShell transfer action, while a nonempty one transports only the exact transient source `chat_session_id` and directs the empty destination to call `accept_sub_agents(source_chat_session_id=...)` before any PowerShell session allocation. The complete map moves only on confirmed `status=accepted`; errors/uncertainty do not authorize a blind retry or ownership claim, and no live session IDs or agent handles enter durable guidance;
- Chat Context-backed handoffs reference the verified context and its next action without duplicating recoverable state; generic handoffs without a durable continuity owner remain self-contained;
- chat-derived and transient state is visibly identified;
- no source authority, dirty work, validation, or next transition is invented;
- the composed prompt is directly executable in a fresh chat and is not represented as durable guidance;
- `prompt_only` emits that prompt and performs no fresh-chat creation;
- `fresh_transfer` obtains the current chat through `get_current_chat`, invokes `create_fresh_chat_with_prompt` exactly once, requires `destination_url` / `submitted=true`, reproduces the returned `destination_url` verbatim without reconstruction in the source result, and hands the successful user-facing destination to the user rather than treating it as a temporary test resource;
- failed or ambiguous default transfer fails closed without a prompt-only fallback;
- Handoff remains one-way and emits no `Wake Up from` or return-to-source protocol.
