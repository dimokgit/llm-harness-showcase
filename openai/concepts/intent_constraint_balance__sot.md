---
title: Intent–Constraint Balance — SoT
pip_type: STANDARD
pip_scope: per_task
pip_priority: governing

standard_id: intent_constraint_balance
version: v2
last_pip_update: 2026-07-26
status: active
source_reference: DSPy + Speaking with Intent + FollowBench + ComplexBench + DSPy Assertions
---

# Intent–Constraint Balance — SoT

## Purpose

Define how LLM-facing instructions should balance clear intent with necessary constraint.

The objective is not to minimize instruction length. It is to place control at the right level: communicate the outcome and the context needed for judgment, preserve model freedom where several methods are acceptable, and constrain only properties that must remain fixed regardless of the chosen method.

## Core thesis

> State the objective, relevant context, and meaning of success clearly. Let the LLM determine the procedure unless the procedure itself is part of the required behavior. Preserve exact constraints only for true invariants, and enforce mechanically decidable invariants mechanically when practical.

A capable LLM should not be treated as a brittle script interpreter. Its value lies partly in constructing a suitable approach from the task, context, and desired result. Instructions should exploit that capability rather than replace it with a hand-written simulation of every intermediate decision.

This principle may be described as **intent-first declarative control**. The instruction declares what is being accomplished and what must be true of the result. The model retains responsibility for selecting and adapting the method inside those boundaries.

## Why intent comes first

A clear objective gives the model an organizing frame for interpretation and planning. Relevant context tells it which facts and trade-offs matter. A meaningful success condition lets it compare possible approaches against the actual goal rather than merely reproduce the surface form of an example or checklist.

When intent is weak, procedural detail does not repair the underlying ambiguity. The model may follow each local instruction while producing a result that misses the real purpose. Conversely, when intent is explicit, the model can often infer routine sequencing, adapt to evidence discovered during execution, and choose among several valid paths without requiring every step to be prescribed in advance.

The default assumption should therefore be that semantic procedure is delegated to model judgment. A procedural instruction must earn its place by protecting something the outcome genuinely requires.

## What constraints are for

A constraint is justified when it preserves a property that matters independently of one preferred implementation. Authority boundaries, safety and legal requirements, external interface contracts, irreversible mutation boundaries, required output properties, and acceptance conditions are examples of constraints that may remain valid across many possible procedures.

Order and state transitions can also be true invariants, but only when their sequence is part of the behavior being promised. If several sequences lead to the same acceptable result and no external contract distinguishes them, prescribing one sequence is usually an implementation preference rather than a requirement.

The important question is not whether a proposed instruction sounds prudent. It is whether removing it would permit an outcome that violates the real objective or a genuine invariant. A line that merely selects one acceptable route among several should normally be omitted unless evidence shows that the narrower route materially improves reliability.

## Content admission precedes constraint wording

Before adding content whose only purpose is to exclude a behavior, establish that the behavior is independently plausible from the objective, current context, evidence, or a true invariant. If removing the exclusion leaves no realistic harmful path, omit the concept rather than naming it defensively.

For a probabilistic interpreter, naming a behavior is not contextually neutral. The mention can make the behavior and nearby alternatives more salient, create a new comparison or safeguard task, or imply that the behavior is relevant even when it was not previously in the option space. A speculative exclusion can therefore create the off-path attractor it claims to prevent.

This admission test precedes polarity and rule shape. Rephrasing an unnecessary prohibition positively does not repair the defect; the question is whether the excluded concept belongs in the document at all.

## Mechanical precision belongs in machinery

Prompt prose is a weak substitute for mechanical enforcement. When an exact property can be decided by a schema, type system, validator, test, tool precondition, transaction boundary, or compiler, that mechanism should carry the exactness when practical.

The prompt may still explain why the property matters, but it should not expand a mechanically decidable check into a long imitation of the checker. Doing so increases context load while leaving enforcement probabilistic.

This produces a useful division of labor. The LLM handles semantic judgment, synthesis, adaptation, and method choice. The surrounding system handles properties that must compile, resolve, match, validate, or fail deterministically. The boundary is not based on whether a requirement is important; it is based on which part of the system can enforce it most reliably.

## Why procedural over-specification is harmful

Every additional instruction consumes attention and creates another possible interaction with the rest of the instruction set. Individually reasonable rules can accumulate into a control surface that obscures the objective, contains overlapping formulations, preserves assumptions from old examples, or creates conflicts that are visible only when several rules are composed.

This failure mode is not merely verbosity. It changes what the model optimizes for. Instead of pursuing the intended result, the model may prioritize local literal compliance, treat incidental procedure as authoritative, or fail one of many constraints whose combined relationship was never made coherent.

Instruction-following benchmarks show that satisfying composed constraints remains materially harder than satisfying simple instructions. The practical response is not to remove necessary boundaries. It is to avoid turning preferences, reminders, and speculative failure prevention into equal-status obligations.

Misses should not automatically produce more rules. First determine whether the real problem was unclear intent, missing context, a genuine invariant, stale or conflicting instructions, or the absence of a mechanical check. Adding procedure before identifying the failure source often creates Death by Rules without fixing the underlying problem.

## When procedure is part of the requirement

Some work legitimately requires prescribed procedure. A runbook may promise reproducibility. A safety-critical operation may require checks in a particular order. A migration or transaction may need an exact sequence because intermediate states have external effects. A protocol may define behavior through its transitions rather than only through its final output.

In those cases, the procedure is not an arbitrary limitation on model judgment; it is part of the intended result or a true invariant. Even then, the document should specify the smallest procedure that carries that requirement and leave incidental implementation choices open.

## What this principle does not mean

Intent-first control does not mean that fewer words are always better, that constraints are inherently harmful, or that an LLM should be trusted without validation. It does not replace domain context, evidence, safety boundaries, source authority, or acceptance criteria.

It also does not require every semantic instruction to be vague. Intent can be precise. Success can be demanding. Context can be extensive. The distinction is between precision about the required result and unnecessary prescription of the route taken to reach it.

The goal is neither maximum autonomy nor maximum control. The goal is to preserve model judgment where judgment adds value and to make true invariants explicit at the strongest available enforcement layer.

## Ownership

This SoT owns the judgment of whether an LLM-facing constraint is justified by the intended outcome or a true invariant.

`positive_rule_bias__sot.md` owns the polarity of admitted rule content, including whether a retained requirement should be stated positively or remain a justified prohibition. `llm_first_rule_type__sot.md` owns the form of a retained rule: heuristic judgment or deterministic rule shape. `llm_first_mechanical_expression__sot.md` owns the representation of genuinely mechanical behavior. `llm_document_clarity.md` owns broader clarity and low-noise wording. Schemas, validators, tools, tests, and execution owners retain responsibility for mechanical enforcement.

## Research basis

This doctrine synthesizes several complementary findings rather than claiming that one study proves a universal prompting law.

[DSPy](https://openreview.net/forum?id=sY5N0zY5Od) demonstrates that complex LM systems can be expressed through succinct declarative modules and optimized against outcome metrics instead of relying only on long, hand-crafted prompt templates. [Speaking with Intent](https://aclanthology.org/2025.inlg-main.39/) reports that explicit high-level intent can improve reasoning and generation across multiple task families.

[FollowBench](https://aclanthology.org/2024.acl-long.257/) and [ComplexBench](https://arxiv.org/abs/2407.03978) show that composed instruction constraints remain a significant challenge for LLMs. Their relevance here is not that constraints should disappear, but that each added constraint has a real compliance cost and should protect something that matters.

[DSPy Assertions](https://arxiv.org/abs/2312.13382) illustrates the complementary mechanical principle: important computational constraints can be represented and checked by the surrounding system, improving constraint satisfaction without depending exclusively on additional prompt prose.
