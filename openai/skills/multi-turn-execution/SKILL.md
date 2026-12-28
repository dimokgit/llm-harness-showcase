---
name: multi-turn-execution
description: >
  Manage same-chat execution checkpoints for bounded authorized work when MTE is requested or active,
  later execution should wait for an earlier result or reconciliation, the bounded objective
  explicitly requires exhaustive traversal or reconciliation across a complete set of multiple
  independently checkable items or sources, or one-shot execution is likely to be long, complex,
  tool-heavy, stateful, fragile, or difficult to recover. Reconcile checkpoints and queue the
  next continuation without submitting it.
argument-hint: "Describe the bounded execution to progress across turns."
skill_type: orchestrator
---

# Multi-Turn Execution

Own execution checkpointing across assistant turns for one bounded authorized objective.

A checkpoint is an assistant-turn boundary in execution. It may coincide with a semantic work-unit boundary or fall inside one. Reaching a checkpoint does not itself create a Planner, Review, Grilling, Producer, or other owner lifecycle transition.

## Activation

Resolve MTE activation before substantive execution and reassess when remaining execution materially changes. Activate MTE for the current turn when any condition below holds; each condition is sufficient:

- MTE is explicitly requested or already active; or
- later execution should wait for an earlier result or reconciliation; or
- the bounded objective explicitly requires exhaustive traversal or reconciliation across a complete set of multiple independently checkable items or sources; or
- one-shot execution is likely to be long, complex, tool-heavy, stateful, fragile, or difficult to recover.

When an activation condition holds, MTE governs the remaining substantive execution. No numeric size, duration, or tool-count threshold applies. An execution checkpoint continues the same bounded task; it is not terminal stopping. Instructions to work through or continue until the bounded objective is complete constrain terminal completion, not assistant-turn checkpointing, unless the user explicitly requires one-turn execution or forbids intermediate checkpoints. An active MTE continuation resumes the same bounded execution.

## Authority

MTE owns checkpoint/cursor progression and assistant-turn boundaries.

The governing execution source and participating capabilities retain their semantic meaning, lifecycle, required dependencies and ordering, procedure, and substantive results.

Checkpoint adaptation stays inside the bounded objective and existing authority and preserves governing dependencies and ordering.

## Progression

Make reliable progress across execution checkpoints for the bounded objective.

For each active MTE turn:

1. Resolve actual execution state and select the current checkpoint.
   - Each explicit step in the user’s task list defines a checkpoint. Execute eligible steps in listed order, each in its own assistant turn.
   - Use LLM judgment to choose checkpoint boundaries the user leaves open. When choosing before substantive execution, select a nonterminal checkpoint if independent work can be deferred without violating dependencies.
2. Execute through that checkpoint with the applicable owners. Reconcile actual evidence and owner-state changes; interpret delegated assessments by their findings while the governing owner retains its checklist and lifecycle.
3. Judge whether additional validation materially improves the next decision or acceptance. Honor mandatory governing gates. When warranted, select an appropriate workflow using the distinction map below and provide enough context for it to evaluate the concrete target.
4. Integrate findings and recompute remaining checkpoints, preserving governing ownership, dependencies, and order. Continue; make and revalidate the smallest justified correction only when authorized; or stop for completion, a blocker, a required user decision, or repeated attempts without material progress.
5. If execution can continue within existing authority, identify the next checkpoint and apply the Continuation rule; otherwise stop. Do not execute the next checkpoint in this turn.

### Validation distinction map

Use this map to inform selection, not to impose a validation cadence or replace the selected workflow's own instructions.

- `\REVIEW` — Specialized conformance and defect assessment against applicable standards.
- `\SCOPE` — Broader evidence-backed assessment of correctness, completeness, or a decision.
- `\SCOPE \DRILL` — Causal investigation of an unresolved problem.
- **No additional validation** — Proceed when further scrutiny would not materially improve the next decision and no governing gate requires it.

## Continuation

Treat same-chat continuation as a delta, not a handoff: identify the next checkpoint and rely on existing conversation context. Recover durable owner state when needed; repeat context only to resolve genuine ambiguity.

When a delegated workflow will supply the next user turn (e.g., Challenger's direct result), leave the composer untouched and end this turn. Reconcile that result before advancing MTE.

Otherwise, queue one same-chat continuation using Local Chrome `set_chat_prompt_text`. If queueing fails, report the failure and stop rather than claiming continuity exists.
Use the exact `chat_url` already established by the Project Core when queuing the same-chat continuation.

Fresh-chat transfer belongs to Handoff. Inter-chat transport belongs to the two-chat runtime.

## Result

Every response produced while Multi-Turn Execution is active must emit exactly one visually prominent status line in the form `↪ multi_turn_execution_status = ON|OFF`.

This status is the current chat's MTE continuation signal for fresh-turn interpretation and user-visible state. It carries no authorization by itself and does not activate MTE in unrelated chats.

- `↪ multi_turn_execution_status = ON` when MTE remains active after this response and the next user turn remains part of the same bounded execution.
- `↪ multi_turn_execution_status = OFF` when MTE was active for this response but does not remain active after it.
