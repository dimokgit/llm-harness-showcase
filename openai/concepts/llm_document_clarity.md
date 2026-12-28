---
title: LLM Document Clarity — SoT
pip_type: STANDARD
pip_scope: per_task
pip_priority: governing
llf_profile: executable_complex
standard_id: llm_document_clarity
version: v8
last_pip_update: 2026-08-23
status: active
source_reference: fixes_01.md + xref_processor__aos.md + project conversation lessons
---

# LLM Document Clarity — SoT

## Real purpose
Define generic clarity rules for Markdown documents intended to be tolerably reviewed by a human and reliably continued, validated, or executed by an LLM.

This standard exists to keep broad document-quality rules out of narrower subject standards such as processor standards, AOS files, or subject SoTs.

## What it is
A generic clarity SoT for LLM-first documents.

It governs wording clarity, human-reviewable mechanical expression, local interpretability, definition discipline, and low-noise rule shape.

## What it is not
This standard is not:
- a processor
- an AOS
- an AOR executor
- a subject-specific doctrine file
- a substitute for subject rules, output schemas, or run corridors
- a peer doctrine layer for narrower lints that operationalize one subset of this standard

## Scope boundary
Use this standard for generic document-quality questions such as:
- whether wording survives a fresh chat or sandbox
- whether a phrase is mechanically clear or semantically blurry
- whether specialized terms earn retention and remain locally interpretable when load-bearing
- whether synonyms or slogans are increasing entropy
- whether near-duplicate rules should be merged or removed
- whether compressed wording is too dense or too underspecified for fresh-chat use

Do not use this standard to decide subject doctrine, processor output fields, AOS/AOR classification, executor workflow order, or the representation choice for a load-bearing mechanic.

## Related source owner
Representation choice for load-bearing mechanics is owned by [LLM-First Mechanical Expression — SoT](llm_first_mechanical_expression__sot.md).

Use this document for broader clarity questions; do not duplicate that rule here.

## Level hint model
This standard may carry lightweight `primary_level` hints to help processors or review ladders sequence passes.

Allowed values:
- `term`
- `sentence`
- `unit`
- `document`

These hints are operational routing aids, not separate doctrine layers.

A rule may have spillover effects at other levels. Treat `primary_level` as the default first-pass lane, not as an exclusive taxonomy.

## Core clarity rules

### 1. Fresh-chat safety
Primary level: `term`
A rule, definition, or label should still be interpretable in a fresh chat with no prior discussion.

### 2. Prefer mechanical wording over slogans
Primary level: `sentence`
Prefer wording that states what happens, what owns meaning, or what must be checked.

Avoid short slogan-like lines when a nearby sentence already states the real mechanic more clearly.

### 3. Prefer self-explanatory terms
Primary level: `term`
Prefer self-explanatory wording over introducing or defining a specialized term.

Retain a specialized term only when it carries a useful distinction or compression.

### 4. Keep local definitions minimal and useful
Primary level: `term`
Define only the terms that change interpretation or execution.

Do not build heavier abstractions than the document actually needs.

If a simpler upstream rule already explains the mechanic, prefer importing that rule over creating a new local abstraction.

### 5. Keep one rule in one place
Primary level: `document`
Do not keep both:
- a concrete rule, and
- a slogan or paraphrase of the same rule nearby

Do not keep two adjacent sections that restate the same behavior in slightly different words.

### 6. Keep synonyms under control
Primary level: `term`
Avoid unnecessary synonym spread for the same concept.

If one document uses multiple labels for one mechanic, prefer one canonical term and remove the rest unless a distinction is truly needed.

### 7. Keep abstractions proportional
Primary level: `unit`
A document should not carry a heavier conceptual model than the real mechanic requires.

If a simpler rule explains the behavior cleanly, prefer the simpler rule.

### 8. Keep section roles explicit
Primary level: `unit`
A section should do one main job.

Avoid sections that mix:
- doctrine
- runbook steps
- validation output rules
- generic style advice
- patch policy

If one section is doing more than one of those jobs, split it or move the extra material upstream or downstream.

### 9. Prefer explicit ownership language
Primary level: `sentence`
When a document assigns work across carriers or surfaces, state ownership explicitly.

Prefer wording such as:
- X routes
- Y owns the canonical content
- Z remains the stable reference in prose

This is usually clearer than metaphorical “clean split” language.

### 10. Remove blur that adds no acceptance value
Primary level: `sentence`
If a line does not change interpretation, validation, routing, mutation, or acceptance, it should earn its keep very clearly.

Otherwise remove it.

### 11. Reject cosmetic rewrites
Primary level: `document`
Do not propose or apply a wording change unless it does at least one of these:
- removes a realistic ambiguity
- resolves a scope or rule conflict
- normalizes a load-bearing term
- prevents a plausible wrong execution or validation path
- makes acceptance, routing, ownership, mutation, or other operational behavior clearer

Reject edits that preserve the same fresh-chat interpretation and only change:
- tone
- cadence
- brevity
- synonym flavor
- emphasis without behavioral effect

If old and new wording would lead to the same plausible interpretation and action path in a fresh chat, treat the change as cosmetic and keep the original.

## Common blur patterns
Watch for these failure modes:
- slogan lines that feel meaningful only in-context
- metaphorical pressure wording
- compressed house jargon where self-explanatory wording would be clearer
- heavier abstractions than the mechanic requires
- duplicate sections that restate the same corridor
- synonym drift across nearby rules
- section names that do not match the real job of the section
- dense labels that compress a mechanic without clearly naming it
- underspecified labels that permit multiple plausible interpretations in a fresh chat

## Repair moves
When a clarity problem is found, prefer this repair order:
1. remove a redundant line if the real rule already exists nearby
2. replace blur with concrete wording
3. import the simpler upstream rule instead of inventing a new abstraction
4. define a specialized term locally only when it still earns retention after simplification
5. split overlapping sections only when deletion or merge is not enough

## Minimal clarity check
Before accepting an LLM-first document, ask:
- would a human reviewer understand the intended meaning without recent conversation context
- would this still be clear in a fresh chat
- do specialized terms earn retention and remain locally interpretable when load-bearing
- does one concept have one main name
- are slogans doing real work
- would a proposed rewrite change interpretation or action, or only rephrase the same result
- do adjacent sections overlap materially
- is the abstraction level justified by the real mechanic
- does each section have one clear job

## Derived lint relationship
A narrower lint, checklist, or processor may operationalize one subset of this standard for faster triage.

Such artifacts remain subordinate to this SoT and must not be treated as a separate peer doctrine layer.

A high-density or high-entropy check is acceptable as a first-pass screen when it is used to flag candidate wording that may violate this standard’s freshness, definition, synonym, or abstraction rules.

That kind of check should not decide document acceptability on its own.

Its job is triage, optionally using the parent standard's `primary_level` hints to route the first review pass:
- surface terms or lines that may be too compressed, too underspecified, too slogan-like, or too dependent on recent context
- route those candidates into a full clarity review under this standard

## Minimal density and entropy triage
When using a first-pass density or entropy lint, ask:
- would this term or line be understandable in a fresh chat
- if specialized, does it earn retention and remain locally interpretable when load-bearing
- does it name a concrete mechanic, owner, route, mutation, acceptance rule, or validation behavior
- does it compress a mechanic that would be clearer in plain language
- would replacing it with plain language change interpretation, or only lower friction

If the answer set suggests multiple plausible interpretations, route the wording into full review under this standard rather than accepting or rejecting it from the lint alone.

## Reference relationship
Use this standard as a generic clarity layer.

Let subject SoTs define subject meaning.
Let AOS files define compact per-turn behavior or defaults when that behavior must stay available.
Let AOR files define structured triggered executor behavior.
Let processors define run-triggered validation or transformation behavior; processors may overlap with AOR when processor execution is the workflow.
Let derived lints or checklists provide cheap first-pass triage under this standard, not alongside it.
