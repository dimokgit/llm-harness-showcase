---
pip_type: REFERENCE
pip_scope: per_task
pip_priority: supporting
llf_profile: nav_only_reference
standard_id: wiki_prompt_library
version: v1
last_pip_update: 2026-06-24
title: Wiki Prompt Library
artifact_role: wiki_synthesis
---

# Wiki Prompt Library

## Purpose

Provide short, reusable prompt entrypoints for common repo workflows.

This file is a wiki prompt library. It does not create source doctrine, executable authority, or workflow rules. If a prompt here conflicts with a source-owner document, the source owner wins.

## Use rule

Default to the shortest prompt that names the command, target, and mode.

A good library prompt should be:
- one line by default
- easy to type from memory
- clear about whether patching is allowed
- routed to source owners by WIKI, not stuffed with the full checklist
- expandable only when the short form proves ambiguous

## WIKI prompts

| Need | Default prompt | Expected behavior |
| --- | --- | --- |
| Route a topic | `\WIKI route <topic>` | Find the most specific wiki/source-owner route. |
| Classify executable Markdown | `\WIKI classify <path> as executable MD` | Use executable Markdown governance to classify PIP, SoT/AOS/runbook/processor/compiler/support role. |
| Find source owners | `\WIKI source owners for <topic>` | Identify governing docs and separate route maps from source authority. |
| Analyze before patching | `\WIKI analyze <path> for <issue>. No patch.` | Inspect the target and report findings without editing. |
| Classify with patch recommendation | `\WIKI classify <path> and recommend patch/no patch` | Classify, state issues, and recommend whether a patch is warranted. |
| Apply a specific docs patch | `\WIKI patch <path>: <small change>` | Apply only the named Markdown/docs change when patch consent is explicit. |

## Wiki onboarding prompts

Use these when the task is about onboarding a source lane into wiki routing/orientation while preserving source ownership. Friendly `\WIKI onboarding ...` prompts should route to `openai/execution_spec/wiki/wiki_onboarding_processor.md`; they are easier to type than the processor's internal command syntax.

| Need | Default prompt | Expected behavior |
| --- | --- | --- |
| Get safe help | `\WIKI onboarding HELP` | Return purpose, modes, inputs, stop conditions, and non-actions without writing files. |
| Check suitability | `\WIKI onboarding suitability for <source lane>. No patch.` | Decide whether the source lane should be onboarded, deferred, excluded, or reviewed as already onboarded. |
| Create an intake record | `\WIKI onboarding intake for <source lane>. No patch.` | Record candidate lane, reader need, likely routing shape, exclusions, and cleanup risks. |
| Design a wiki surface | `\WIKI onboarding design for <source lane>. No patch.` | Propose the smallest faithful wiki surface without creating files. |
| Audit route coverage | `\WIKI onboarding audit <wiki path> against <source lane>. No patch.` | Check routing coverage and source-owner boundaries without editing. |
| Review conformance | `\WIKI onboarding conformance for <wiki path>. No patch.` | Review an existing wiki citizen against onboarding rules. |
| Apply approved onboarding | `\WIKI onboarding apply <source lane> to <wiki path>. Approved paths only.` | Apply only after explicit approval, approved paths, precondition checks, non-actions, and validation plan are present. |

Apply prompts are intentionally harder to trigger than review prompts. They require explicit source lane, explicit approved wiki output paths, approval state, and non-actions such as no source moves, no source rewrites, and no cleanup/delete/archive unless separately authorized.

## Planner prompts

| Need | Default prompt | Expected behavior |
| --- | --- | --- |
| Create a plan | `\PLAN <topic>` | Produce or update a discussion-ready plan, without implementing unless separately requested. |
| Audit plan relevance | `\PLAN \RELEVANCE <repo-relative-container-path>` | Reconstruct the lane independently, classify stale or contaminated plan claims, and return `RETAIN | PRUNE | SUPERSEDE | RESET` without mutating planner state. |
| Reconcile a closed plan | `\PLAN \REC <repo-relative-closed-plan-path>` | Extract future-development knowledge into live maintained owners, then reduce historical residue toward the smallest lifecycle-valid closed plan; report-only unless patch authorization is supplied separately. |
| Spawn a plan from a grown task | `\PLAN \SPAWN <task-or-step> from <source plan>` | Convert the task/step into a separate plan; add context-only `Related plans` when useful and add a canonical `Depends on` edge only for an explicit wait. |
| Audit next planner action | `\PLAN \NEXT <lane>` | Evaluate dependency reconciliation, blockers, validation, stale artifacts, Relevance Gate routing, Stage validity, and Spawn Gate classification, then report the single next candidate without mutating planner state. |
| Select next planner step | `\PLAN \NEXT \SELECT <lane>` | Run the same checks, reconcile finalized dependency edges, and persist at most one valid `next | ready -> active` transition with the required durable plan-state refresh. Do not implement the selected step. |
| Close a plan | `\PLAN \CLOSE <repo-relative-container-path>` | Close and commit one exact plan/task container: reconcile dependencies, audit terminal steps, record `State: closed` plus close evidence, perform the authorized primary close commit, and perform any exact dependency-release commit derived by Close Gate. Use `\PLAN \NEXT` for audit-only close readiness and `\COMMIT` for commit work independent of closure. |
| Continue first step | `do step 1` | Execute only the first unresolved plan step. |
| Continue next step | `what next` then `go` | Propose the next plan step, then execute when approved. |
| Run deterministic dissection analysis through WIKI | `\WIKI \DISSECT <target> for <question>. No patch.` | Dispatch deterministically through the wiki command map to the LLM synthesis via dissection SoT for targeted analysis, merge/readiness judgment, consolidation, or source-owner preservation. |
| Create fresh-chat handoff through WIKI | `\WIKI \HANDOFF current focused lane` | Dispatch through the wiki command map to the Handoff skill, apply the Planner Handoff Gate when an active plan carries the lane, and emit transport text without creating or requiring `*.handoff.md`. |
| Commit focused lane | `\COMMIT current focused lane` | Route through Planner, finalize the active plan and linked task/note state, stage only scoped files, and commit. |

## Review prompts

| Need | Default prompt | Expected behavior |
| --- | --- | --- |
| Review for classification drift | `\WIKI classify <path> and flag boundary risks. No patch.` | Report role/authority/activation mismatch risks. |
| Review prompt usability | `\WIKI review prompt UX for <workflow>. No patch.` | Check whether the workflow can be invoked by a short prompt. |
| Review stale wording | `\WIKI analyze <path> for stale terms: <terms>. No patch.` | Explain whether terms are stale, bounded, or acceptable in context. |

## Skill maintenance prompts

| Need | Default prompt | Expected behavior |
| --- | --- | --- |
| Get safe help | `\WIKI \SKILL HELP` | Show supported actions, required sources, mutation rules, stop conditions, and receipt shape without writing. |
| Classify one skill | `\WIKI \SKILL CLASSIFY <skill-path>` | Read the skill concept and type SoT, then report the dominant owned result and primary `skill_type`. |
| Review one skill | `\WIKI \SKILL REVIEW <skill-path> for <concern>. No patch.` | Check activation, ownership, delegation, terminal result, type, and synchronized surfaces without editing. |
| Design a new skill | `\WIKI \SKILL CREATE <name> for <owned-capability>. No patch.` | Design the smallest package and synchronized change set without creating files. |
| Update an existing skill | `Update <skill-path> for <change>. No patch.` | Route the natural-language request to skill maintenance and report the smallest synchronized change set. |
| Materialize a declaration | `\WIKI \SKILL MATERIALIZE <skill-path>. Go patch.` | Validate the type, update the target declaration, and update the materialization tracker in the same change set. |
| Audit the lane | `\WIKI \SKILL AUDIT ALL. No patch.` | Check in-scope skills for classification drift, ownership blur, and stale synchronization. |

## Repro-first fix prompts

| Need | Default prompt | Expected behavior |
| --- | --- | --- |
| Run the command without patching | `\WIKI \REPROFIX <issue>. No patch.` | Dispatch through the wiki command map to `openai/skills/repro_first_fix/SKILL.md`; reproduce or identify the error, gather diagnostics, assess cause, and propose a fix without editing behavior. |
| Route the skill | `\WIKI route repro-first fix` | Route to `openai/skills/repro_first_fix/SKILL.md` through the skills wiki route map. |
| Use the skill directly without patching | `Use repro_first_fix on <issue>. No patch.` | Invoke the skill without command-map dispatch; reproduce or identify the error, gather diagnostics, assess cause, and propose a fix without editing behavior. |
| Approve the proposed fix | `go patch proposed repro_first_fix resolution` | Patch only after the reproducer, diagnostics, cause assessment, proposed resolution, and approval are present. |

## Patch prompts

| Need | Default prompt | Expected behavior |
| --- | --- | --- |
| Apply accepted wording | `go patch the accepted wording in <path>` | Patch only the already-discussed wording. |
| Make docs-only fix | `go docs patch: <change>` | Apply a Markdown/docs-only patch and validate it. |
| Do not commit | `patch only, no commit` | Leave changes unstaged/uncommitted after validation. |
| Commit after validation | `commit this focused lane` | Commit only the validated focused lane. |

## Bad prompt shapes

Avoid these unless the user explicitly wants a detailed one-off run:
- long checklist prompts for routine classification
- prompts that include source-owner doctrine inline
- prompts that say both “analyze” and “patch” without clear patch consent
- prompts that ask WIKI to replace a source-owner decision
- prompts that hide the target path or mode

## Expansion rule

When a one-line prompt fails, add only the missing constraint.

Example:

```text
\WIKI classify openai/execution_spec/pip_processor.md as executable MD
```

If that is too broad, expand minimally:

```text
\WIKI classify openai/execution_spec/pip_processor.md as executable MD. No patch. Focus on PIP/AOS/runbook/processor/compiler boundaries.
```
