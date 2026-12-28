---
pip_type: STANDARD
pip_scope: per_task
pip_priority: governing
llf_profile: executable_complex
standard_id: llm_first_rule_type
version: v8
last_pip_update: 2026-07-22
title: LLM-First Rule Type
source_reference: meeting_protocol_skimming_case_study + llm_friendly SoT
---

# LLM-First Rule Type — SoT

*Date:* 2026-03-02
*Intent:* define a **portable rule-shape** that exploits an LLM’s best feature (heuristic judgment) without turning documents into DBR (“Death by Rules”) traps.

## L0 Runbook (binding entrypoint) (anchor: runbook_l0)

Role: help an LLM (or human+LLM) decide **when** a rule should be “LLM-first” and **how** to write it so that future refactors and lint passes converge with low noise.

**Use this SoT when you are:**
- authoring a new rule in a complex doc, or
- tightening an existing rule that’s producing noisy diffs, over-policing prose, or being selectively followed.

**Core thesis (binding):**
- If the rule’s job is *semantic grouping* or *low-noise editing*, prefer an **LLM-first rule**: write **purpose + constraints + heuristic clue + guardrails**, and avoid algorithmic “do X, then Y, else…” procedure text.
- Working phrase: use **heuristic judgment with mechanical guardrails**. The heuristic part owns semantic judgment; the mechanical part owns compile/resolve/validate gates, required fields, STOP/escalation behavior, and other exact acceptance checks.

`intent_constraint_balance__sot.md` decides whether a proposed constraint deserves to exist because it protects the intended outcome or a true invariant. This SoT applies after that judgment and decides how the retained behavior should be expressed as an LLM-first or deterministic rule.

### Default LLM-first rule carrier (binding default) (anchor: l0_schema_skeleton)

When no narrower runtime, schema, or governing document fixes an exact form, use the following default carrier. Keep every concept that changes execution explicit, and include only fields that carry behavior. A narrower contract may require exact fields or headings and takes precedence.

- **Rule name:** short identifier when the rule needs a local name  
- **Trigger:** when to apply (the detection condition)  
- **Purpose:** what “good” looks like (success criteria)  
- **Heuristic clue:** a compact English hint for what to do  
- **Guardrails:** anti-drift constraints when needed; preserve an equivalent narrower constraint or acceptance field instead of duplicating it  
- **Report:** what to disclose when change logging or auditability matters

## Navigation Corridor (anchor: nav)

### Navigation corridor — Skim Map (rushed routing) (binding) (anchor: skim_map)
Role: minimum routing list for skimming readers. Read **only** this list, then jump by `§<anchor_id>`.

- §runbook_l0 — start here; the thesis + default rule carrier
- §defs — core terms (LLM-first rule, deterministic lane, DBR, satellite)
- §decision_when — decision checklist: LLM-first vs deterministic
- §decision_tree — minimal branching view of the same choice
- §rule_shape — default LLM-first rule carrier (portable template)
- §satellites — the “satellite bullet” pattern (generic, not doc-specific)
- §antipatterns — what causes DBR and noisy diffs
- §eval — regression tests for rule quality and stability

#### Anchor Index (non-binding) (anchor: anchor_index)
- §runbook_l0 — L0 Runbook
- §l0_schema_skeleton — Default LLM-first rule carrier
- §nav — Navigation Corridor
- §skim_map — Skim Map
- §anchor_index — Anchor Index
- §routing_legend — Routing Legend
- §defs — Definitions
- §decision_when — When to use LLM-first rules
- §decision_tree — Decision tree
- §rule_shape — Default LLM-first rule carrier template
- §satellites — Satellite pattern
- §antipatterns — Anti-patterns
- §eval — Evaluation and regression tests
- §references — References

### Routing Legend (anchor: routing_legend)
- `§<anchor_id>` is a hard intra-doc cross-reference. It MUST resolve to exactly one heading that declares `(anchor: <anchor_id>)`.
- Literal placeholders like `§<anchor_id>` (with angle brackets) are metavariables; they are not concrete references.

## Definitions (anchor: defs)

- **LLM-first rule:** a rule written as *purpose + constraints + heuristic clue*, where the “how” is delegated to best-effort semantic judgment rather than fully specified procedures.
- **Deterministic lane:** rules that must be mechanically verifiable (schemas, compile checks, STOP conditions, exact formatting).
- **Heuristic lane:** rules that guide judgment (routing, semantic grouping, “minimal noise” edits) and MUST NOT override the deterministic lane unless an explicit gate says so.
- **DBR (Death by Rules):** when a doc becomes so over-specified that readers (or models) either skim past it or follow it inconsistently, producing brittle behavior and noisy diffs.
- **Satellite (generic):** a section that is real and important, but in a routing list it often serves as *supporting detail* for a “parent” item rather than a primary destination.

## When to use LLM-first rules (anchor: decision_when)

Use an **LLM-first rule** when most of these are true:

- The task is fundamentally semantic: grouping, summarizing, deciding which bucket something belongs to, or choosing the “closest parent.”
- Multiple correct outputs exist, but you care about **low-noise edits** and **intent preservation** more than one exact arrangement.
- The cost of a wrong choice is bounded (it can be caught by review, lint, or a compile check).
- You can write strong guardrails (what not to change) even if you can’t write a perfect procedure (how to change it).

Prefer a **deterministic rule** when any of these are true:

- The task must compile/resolve (anchors, `§...` xrefs, schemas, required headings/fields).
- Incorrect behavior is costly or hard to detect.
- You need stable, auditable “pass/fail” acceptance checks.

## Decision tree (anchor: decision_tree)

Use this only as a compact routing aid for the initial rule-shape choice. When the diagram and the surrounding prose appear to disagree, follow the prose.

```mermaid
flowchart TD
    A[Start: choose rule shape] --> B{Must this compile, resolve, validate mechanically, or carry costly pass/fail behavior?}
    B -->|Yes| C[Use deterministic rule]
    B -->|No| D{Is the task semantic, low-noise, and bounded-risk with multiple acceptable outputs?}
    D -->|Yes| E[Use LLM-first rule block]
    D -->|No| F[Stay deterministic or escalate]
```

Read the diagram narrowly:
- `Use deterministic rule` covers schemas, anchors, xrefs, required headings or fields, STOP conditions, and other mechanically checkable contracts.
- `Use LLM-first rule block` covers bounded semantic judgment where multiple good outputs may exist and low-noise convergence matters more than one exact arrangement.
- `Stay deterministic or escalate` means the task is too mixed, too costly-if-wrong, or too under-specified for the compact LLM-first pattern to be the default.

## Default LLM-first rule carrier template (anchor: rule_shape)

Use only fields that carry behavior for the current rule. Preserve equivalent fields required by a narrower contract rather than duplicating them.

**Rule name:** <when a local identifier is useful>  
**Trigger:**  
**Purpose:**  
**Heuristic clue (LLM-first):**  
**Guardrails or narrower equivalent:** <when anti-drift boundaries are needed>  
-  
-  
-  
**Report:** <when change logging or auditability matters>  
-  
-  
-  

**Rendering modifier (optional; apply only when explicitly requested while working with LLM-first rule carriers):**
- `concise` — compress Guardrails wording but do not remove distinct constraints (if unsure, keep the full constraints).

## Satellite pattern (anchor: satellites)

### Concept
Some routing list items are **satellites**: they’re real sections, but in the routing list they mostly exist as *supporting detail* for a parent item. Satellites can often be removed as standalone bullets and kept as **inline `§...` references** inside the parent bullet, lowering noise without losing reachability.

### Heuristic identification (portable)
A Skim Map bullet is a likely **satellite** when its description reads like:
- exceptions or edge cases (“unless…”, “special case…”, “ignore spans…”)
- STOP-condition details (“STOP when…”, “error when…”)
- version/base gating details (“version regression…”, “base selection…”)
- syntax/legend or “how to read” guidance

### Safe consolidation move (portable)
If bullet count is high, prefer:
- keep the satellite’s **section** unchanged
- move its **reachability** from “bullet” → “inline `§...` mention” inside the most related parent bullet
- stop once the list is within target size

## Anti-patterns (anchor: antipatterns)

- **Algorithm cosplay:** prose that pretends to be a program (“Step 1… Step 2… else…”), when the task is semantic and would be better expressed as intent + guardrails.
- **Over-policing meaning:** lint rules that rewrite existing content because it is “not actionable enough,” causing churn and loss of voice.
- **Hidden objectives:** rules that don’t say what success looks like, only “do these steps,” leading to drift.
- **Miss-driven overcorrection:** adding a larger, more mechanical rule only because an LLM missed an existing instruction, before checking whether the real gap was unclear intent, wrong rule shape, stale context, or missing task intent.
- **Overfitting:** hardcoding mappings to one document’s exact anchors when the underlying pattern is generic (like satellites).

### Correction pattern (anchor: correction_pattern)

When an LLM misses an instruction, do not automatically respond with more procedure. First ask whether the fix needs a deterministic check or a smaller LLM-first rule.

Prefer the smaller LLM-first rule when the behavior needs judgment across varied situations. Add deterministic mechanics only where correctness must compile, resolve, or pass/fail.

## Evaluation and regression tests (anchor: eval)

When you add or modify an LLM-first rule, run these tests:

1) **Diversity test:** apply the rule to 5–10 different real inserts (not one synthetic example). Confirm the outputs remain sensible across varied cases.
2) **Noise test:** measure diff noise qualitatively:
   - Did the change reflow paragraphs or touch unrelated lines?
   - If yes, tighten guardrails (minimal edit distance).
3) **Constraint test:** ensure deterministic lane still compiles (anchors/xrefs/schemas).
4) **Rushed-run test:** a skimming reader should be able to follow the Skim Map and still execute correctly.

## References (anchor: references)

These sources support the *meta-principles* used here: clarity, success criteria, and using structure without over-specifying brittle procedures.

- Anthropic: “Be clear and direct” (prompt engineering guidance).
- Anthropic: “Prompt engineering overview” (focus on defining success criteria + empirical evaluation mindset).
- Anthropic: “Claude 4 prompt engineering best practices” (explicit instructions + add context/why).
- Anthropic: “Prompt improver” (iterative refinement approach; emphasize test cases and robustness).
