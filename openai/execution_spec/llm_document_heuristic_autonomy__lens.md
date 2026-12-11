---
title: LLM Document Heuristic Autonomy — Authoring Lens
artifact_role: applied_authoring_review_lens
source_reference: openai/concepts/intent_constraint_balance__sot.md
status: reference
---

# LLM Document Heuristic Autonomy

## Use and authority

Use this lens when creating, revising, or validating Markdown that guides an LLM's judgment or execution. Its question is whether the document **informs sound choices or unnecessarily makes those choices for the model**.

This is an applied lens, not a new SoT, mandatory validation cadence, or automatic activation rule. [Intent–Constraint Balance](../concepts/intent_constraint_balance__sot.md) owns constraint admission; [LLM-First Rule Type](../concepts/llm_first_rule_type__sot.md) owns rule shape; [Mechanical Expression](../concepts/llm_first_mechanical_expression__sot.md) owns representation; [Document Clarity](../concepts/llm_document_clarity.md) owns clarity. Actual execution owners and tool contracts retain their gates.

## Distinguish knowledge from obligation

When assessing an instruction, preserve the difference between:

- **Knowledge for judgment:** domain context, capability distinctions, tradeoffs, evidence cues, and examples that help the model select a suitable method. Retain useful detail; compression is not the goal.
- **Required outcome or boundary:** objective, success criteria, authorization, ownership, dependencies, external contracts, genuine invariants, required validation, and stop conditions. State these precisely; use tools, schemas, or tests for mechanically decidable properties where practical.
- **Suggested method:** one plausible route to the outcome. Keep it descriptive or illustrative while other routes can satisfy the same requirements. Make it obligatory only when that method or sequence is itself part of the contract.

**Removal test:** Would deleting this instruction permit a materially wrong result, or merely permit another valid path? A valid alternative is evidence against unnecessary prescription, not against useful context.

## Distinction maps should expand informed choice

A good capability or distinction map explains **what each option is good for, what evidence it provides, and its limitations**. This can supply domain knowledge the model does not already possess. It need not be a closed list of permitted moves.

A map's entries do not, by themselves, impose a fixed if/else selector, exhaustive search, required order, or recurring cadence. Attach those obligations only when an actual invariant or external contract warrants them. Preserve genuine owner boundaries and mandatory gates even when method selection remains heuristic.

*Illustration:* “Static checks catch exact contract failures; semantic review evaluates meaning and fit; live probes test observed external behavior” informs selection. “After every edit, run all three in that order” is a separate procedural obligation requiring its own justification.

## Revision and validation probe

Evaluate the document against its actual objective and governing contracts:

- Can a capable model choose among materially different successful approaches using the context supplied?
- Does any mandatory step exclude a valid approach without protecting an invariant or proven reliability need?
- Is a claimed defect observed or supported by a realistic compliant-looking failure path, rather than invented to fill a checklist?

Improve missing knowledge, unclear success, or a genuine gate at its proper owner. Remove or relax unearned procedure without discarding useful distinctions. Judge a revision by changed interpretation, decisions, or acceptance—not by shorter text or increased rule count.

**Core principle:** Give the LLM the knowledge required for informed judgment, not a simulation of that judgment.
