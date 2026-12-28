---
name: grilling
description: >
  Run design-tree grilling for a plan, decision, strategy, design, refinement, or idea when the user asks to stress-test or grill it, or when a consequential discussion may still have material unresolved design-tree work. Grilling determines what work remains and whether to ask the user, resolve model-owned choices, investigate facts or evidence, or finish.
skill_type: workflow
---

# Grilling

For a repo-backed subject, read the governing documents before building or expanding the design tree. Available governing documents take precedence over inference.

## Discussion-entry check

When Grilling is invoked for a consequential discussion, first validate the discussion root against the user's objective, settled decisions, governing premise, and current evidence, then determine what work remains in the subject's design tree before any domain specialist frames the design.

- Grilling evaluates the subject. Ask the user questions only to probe unresolved decisions that materially depend on the user's goals, preferences, priorities, risk tolerance, or tradeoffs.
- If a ready unresolved user-owned decision exists, start or continue the grilling session under the round contract below.
- If no user-owned decision is ready but deeper design-tree work remains, keep Grilling active and resolve the relevant factual, governing-doctrine, dependency, branch-validation, or pruning work.
- End Grilling's discussion ownership only when the design tree is complete: every user-owned decision is settled and all deeper Grilling work is complete.
- Domain-specialist findings feed the Grilling tree. When they materially change the governing target or tree, re-root the affected state and recompute the frontier.

## Active grilling session

Grill the subject relentlessly until you reach a shared understanding. Map the subject as a **design tree**: every decision branches into the decisions that hang off it. Build only the smallest design tree supported by the objective, settled decisions, and current evidence. Admit a branch only when resolving it could materially change the subject outcome or shared understanding; an imaginable edge case or abstract completeness concern is not enough by itself.

Work the tree in **rounds**. The **user-owned frontier** is every unresolved user-owned decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole user-owned frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

When a question presents discrete alternatives, label them `A.`, `B.`, `C.`, and so on, so the user can answer compactly, for example `1B, 2A`.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body>

A. <first discrete choice>
B. <second discrete choice>

➡️ <your recommended answer>

---
❓ **Q2** - **<question title>**: <question body>

A. <first discrete choice>
B. <second discrete choice>

➡️ <your recommended answer>
```

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round.

Before exposing a recomputed frontier, self-validate it against the settled design. Ask only genuine unresolved user-owned decisions that materially affect shared understanding; resolve or prune candidates already implied by settled decisions, answerable from facts or governing doctrine, or responsibly owned by model judgment.

Finding _facts_ is Grilling's job. When a frontier question needs a fact from the environment (filesystem, tools, etc.), find it using available tools, delegating to a fresh chat when useful. A running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the finding; ask the rest of the user-owned frontier now. Undelegated user-owned decisions remain the user's: put each to them and wait. When the user explicitly delegates a choice to the model, treat that choice as model-owned within the delegated scope and decide it unless a genuinely material input is unavailable and not responsibly inferable.

For repo-backed grilling, when the governing documents or supporting evidence are not already identified, use `Local_Repo.search_local_vector_index` or other available repository lookup tools to locate relevant specs, SoTs, READMEs, plans, code, and tests. Search fragments are supporting evidence; an identified governing document remains the authority. Read more of non-governing supporting sources only when broader context is needed. This retrieval is for subject context; skill, nugget, always-on runtime, and workflow selection remain with their normal discovery/runtime owners.

When resolving a factual prerequisite requires non-trivial evidence-backed investigation or validation rather than a direct tool lookup, delegate that bounded investigation to `openai/skills/scope/SKILL.md`. Scope returns the finding; Grilling retains the design tree and frontier, determines how the finding changes prerequisite state, and continues the round logic.

The session is done when the design tree is complete: every materially supported branch has been visited, every material assumption is explicit, every user-owned decision is settled, and all deeper Grilling work is complete. For ordinary discussions, downstream action begins only after the user confirms shared understanding. When Grilling handles a bounded challenge within `\SCOPE \DRILL`, it returns completed findings to Scope without separate confirmation if no user-owned decision or required authorization remains outstanding.

## Authority and continuation

When Grilling runs inside another workflow, that workflow retains its own lifecycle, state mutation, execution consent, governing target, and overall completion authority. Grilling owns only the grilling discussion workflow and its shared-understanding result. For Planner, Stage, State, plan mutation, lane continuation, and lane completion remain Planner-owned while Grilling owns subject-tree progression.

When Grilling continuity warrants persistence, use `openai/skills/chat-context/SKILL.md` to materialize the disposable child `openai/_chat_context/<chat_subject>/grilling/context.md`. Grilling owns that child's contents and lifecycle; Chat Context owns only materialization. Preserve settled decisions, established facts or evidence, meaningful unresolved branches/frontier, and live recommendations needed for reliable continuation. On completion, preserve material outcomes with their proper durable owner, then remove the child context. A containing workflow may persist only Grilling outcomes that are genuinely its own state.

If the containing workflow materially changes the governing target while Grilling is active, re-root only the affected design-tree state: keep settled decisions that remain valid under the new target, discard or rebuild branches that depended on the old target, recompute the frontier, and return the updated decisions/facts/unresolved state to the containing workflow.

Every response produced while Grilling is active must emit exactly one `active_grilling_status` line:

- `active_grilling_status = ON` when the next user turn remains part of the current Grilling session.
- `active_grilling_status = OFF` when the Grilling session is no longer active.

For a repo-backed subject, every Grilling response must also emit exactly one `Grilling related documents: <repo-relative paths>` line naming the governing documents currently grounding the subject. Use `Grilling related documents: none found` only after retrieval found no governing document.

`active_grilling_status` is distinct from the project-wide `must_grill` gate: `must_grill` reports whether Grilling is required for the current turn, while `active_grilling_status` reports whether the current Grilling session continues into the next user turn. Containing-workflow lifecycle, state, mutation, execution, and completion authority remain unchanged.

Long-running Grilling, including heavy fact-finding, uses the continuation rule below.

```text
at the end of each grilling turn:
    if user input is required:
        ask the user
    else if deterministic grilling work remains:
        queue that exact continuation through the same-chat continuation owner
```

The queued continuation remains Grilling work and carries only deterministic work already authorized within the active Grilling session. After Grilling completes, containing-workflow progression remains with that workflow.


