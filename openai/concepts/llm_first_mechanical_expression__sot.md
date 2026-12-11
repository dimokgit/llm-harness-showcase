---
title: LLM-First Mechanical Expression — SoT
pip_type: STANDARD
pip_scope: per_task
pip_priority: governing
llf_profile: executable_complex
standard_id: llm_first_mechanical_expression
version: v1
last_pip_update: 2026-07-16
status: active
---

# LLM-First Mechanical Expression — SoT

## Purpose
Make Markdown documents efficient for LLM execution while remaining readable to a human reviewer.

## Binding rule

```text
For each behavior that changes execution, routing, validation, continuation, or acceptance:
    If precise pseudocode is clearer and more compact than concise mechanical prose:
        Use precise pseudocode.
    Else:
        Use concise mechanical prose.

    Express the behavior once.
```

## Guardrail
Add another representation only when it carries distinct information.

## Ownership
This SoT owns representation choice for load-bearing mechanics. [LLM Document Clarity — SoT](llm_document_clarity.md) owns broader document clarity.
