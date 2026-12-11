---
title: LLM Program — SoT
standard_id: llm_program
version: v4
status: active
updated: 2026-07-03
---

# LLM Program — SoT

## Subject

An LLM program is an explicitly bounded instruction system interpreted through probabilistic language inference. It may be carried by one LLM-first document or assembled from multiple supplied messages or artifacts.

## Evaluation unit

Set the evaluation unit to exactly one:

- `document` — one file or one explicitly bounded supplied instruction context;
- `section` — one behavior-bearing section within that document unit.

For a supplied instruction context:

- include only explicitly adopted messages or artifacts;
- exclude ambient conversation, inferred context, and summaries unless explicitly adopted.

## Document rule

**An LLM-first document should be designed like a program, but written for a probabilistic interpreter rather than a deterministic runtime.**

When the program is carried by a supplied instruction context rather than one file, treat the complete bounded context as the document-equivalent unit.

Designed like a program means that its entry, flow, and boundaries are recoverable from the document or bounded context.

Written for a probabilistic interpreter means that wording, placement, surrounding context, and competing instructions affect which path the model follows. Code-like precision alone does not guarantee execution; the intended path must have stronger contextual support than materially different competing paths.

## Section rule

**A behavior-bearing section should be designed like a cohesive subroutine within that program: one dominant job, a recognizable entry path, bounded context and effects, and a clear continuation, return, or stop boundary.**

A behavior-bearing section directly governs interpretation, selection, action, validation, state, output, delegation, continuation, or stopping. Its entry path and required context may be supplied by the controlling instruction context, document, or containing section.

Definitions, rationale, examples, references, history, and static inventories do not need to behave like subroutines merely because they are Markdown sections. They may supply context consumed by behavior-bearing sections.

## Evaluation dimensions

Evaluate the resolved unit through four dimensions:

- **Entry:** how the model recognizes that the unit applies and reaches its intended behavioral path;
- **Flow:** how sequence, branches, state transitions, continuation, return, or stopping are conveyed;
- **Boundaries:** how scope, precedence, authority, effects, required outputs, exceptions, and stopping limits are conveyed;
- **Probabilistic readability:** whether the intended path has stronger contextual support than materially different competing paths.

Length, step count, branch count, and state count may identify where closer inspection is useful. They are not compliance failures by themselves. Record a problem only when concrete wording or structure leaves a material path unclear, unreachable, conflicting, or plausibly easier to misapply.

## Gradation

Apply the following levels from concrete evidence across the four evaluation dimensions:

- **Strong:** all material dimensions are clear, with no material competing interpretation.
- **Adequate:** one or more material dimensions require avoidable inference, but none remains materially ambiguous.
- **Weak:** at least one material dimension remains ambiguous enough to plausibly change execution.

## Acceptance

An evaluation unit satisfies this model when its entry, flow, and boundaries are recoverable without material ambiguity and its intended path has stronger contextual support than materially different competing paths.
