---
name: review
description: >
  Use for \REVIEW, code-review, architecture-review, maintainability-review, instruction-audit,
  exception-audit, and analyze-first refactor requests.
argument-hint: "Name the review target and, when useful, the concern or desired review outcome."
skill_type: router

---

# Review

Resolve the target, select one complete ordered route set, and delegate. Do not copy downstream review procedure, doctrine, inventories, or output contracts into this skill.

## Ownership

This skill owns:

- `\REVIEW` activation;
- target and review-intent detection;
- selection of one complete ordered top-level route set;
- prerequisite order among governing specialized owners and selected package-local workflows;
- narrow patch-consent and required-source guards;
- delegation without reinterpreting downstream results.

Selected specialized owners, `openai/skills/review/code_lens_workflow.md`, and `openai/skills/review/llm_lens_workflow.md` own their downstream procedures, source selection, findings, evidence, output contracts, and terminal results.

## Required sources

Before reviewing:

1. Resolve the concrete target and the smallest surrounding context required to select top-level routes.
2. Read every selected specialized owner or package-local workflow in full.
3. Read applicable repo, project, component, usage, specification, and task instructions that materially govern the target.
4. Let each selected workflow load its own retained source artifacts and required target context.

A missing, unreadable, or materially conflicting source blocks only the evaluations that require it. Continue independent selected evaluations and record each affected result as `BLOCKED`. Stop the review before execution only when a shared prerequisite prevents resolving the target or selecting the route set. Do not invent replacement doctrine.

## Route selection

Run one mandatory applicability sweep before freezing the route set:

```text
resolve target, exact reviewed change, and governing context
-> evaluate every specialized-owner route
-> evaluate the code-behavior workflow
-> evaluate the LLM-behavior workflow
-> freeze one smallest complete ordered top-level route set
-> execute the frozen set
```

Use ordinary LLM judgment to apply the positive cues below. Every retained top-level route needs concrete evidence from the target, changed behavior, governing context, or explicit user concern. Paths, filenames, syntax, and keywords are supporting evidence only.

A user-named lens is the minimum requested outcome. Pass that concern to the applicable workflow without using it to suppress mandatory specialized owners or another independently applicable workflow.

### Specialized-owner applicability

| Required route | Retain when | False-positive guard |
| --- | --- | --- |
| `openai/skills/skills/maintenance.md`, mode `REVIEW` | A repo-local skill package is created or materially changes activation, owned result, delegation, terminal behavior, `skill_type`, behavior-bearing helpers, or synchronized skill claims. | A skill path, `SKILL.md` filename, or wording-only edit is insufficient by itself. |
| `openai/execution_spec/wiki/wiki_onboarding_processor.md`, mode `conformance_review` | The change creates, restructures, mirrors, onboards, or materially changes the structural or source-owner conformance of a wiki citizen, `WIKI.md`, `route-map.md`, or `routing-audit.md`. | Ordinary prose synchronization or a wiki path is insufficient by itself. |
| `openai/execution_spec/routing_auditor.md` | The user requests route coverage, or the change materially alters an auditable route contract: trigger, destination, destination role, action, descent, fallback, public-child coverage or disposition, source-owner boundary, or coverage claim for a resolvable routed node. | Route vocabulary, filenames, descriptive catalog synchronization, or unresolved routed-node and route-map inputs are insufficient. |
| `openai/skills/planner/container_conformance_review.md` | Intended Planner-container identity and review materiality are both positively established by explicit intent, active Planner state, a governing plan/task relation, specific Planner structure, a changed container, or a material container claim. | Paths, `_plans/`, Markdown form, and isolated plan, task, or `STEP` vocabulary are insufficient. |

For wiki-routing collisions, wiki onboarding is the governing owner for onboarding or citizen conformance. Add the routing auditor afterward only for distinct detailed route evidence.

## Code-behavior route

Select `openai/skills/review/code_lens_workflow.md` when the target or smallest relevant unit is code, implementation design, package architecture, maintainability, exception handling, a refactor proposal, or another code-facing behavior or structure under review.

Resolve code-review intent from positive evidence in the target, reviewed change, governing context, or explicit user concern. A source-code path or coding term alone is insufficient when no code behavior, structure, or implementation decision is under review.

Code L1 filters and executes only its selected coding-lens corridor and returns its terminal result to the current Review invocation.

## LLM-behavior route

Select `openai/skills/review/llm_lens_workflow.md` when the target or smallest relevant unit is intended to shape LLM interpretation, execution, routing, validation, state continuity, or output.

Resolve LLM-behavior intent from positive evidence in the artifact role, execution-bearing content, governing context, or the user's stated review concern. Markdown syntax, filename extension, frontmatter, code fences, repository location, and LLM mentions contribute only as supporting evidence. In a mixed document, route only the smallest behavior-shaping unit plus the context required to interpret it. When intent remains unresolved, retain ordinary Review routing rather than delegating defensively.

LLM L1 filters and executes only its selected lens corridor and returns its terminal result to the current Review invocation.

## Freeze and execute

After all applicability decisions, freeze the top-level route set once. Evaluate independent general concerns before specialized ones: selected LLM L1, then selected code L1, then specialized-owner rows in their displayed order. Run an actual evidence or authority prerequisite before the evaluation that depends on it.

Unselected routes disappear from the sequence. The outer invocation owns one execution ledger; every delegated owner returns directly to that invocation; and no delegated owner rebuilds the top-level route set.

Each downstream owner or workflow returns its native terminal result. Record every result, including defects, blockers, and required corrections; continue independent selected routes. A blocked prerequisite prevents only evaluations dependent on it.

The outer invocation reconciles results against target intent, governing authority, and evidence without rewriting native downstream findings. Preserve confirmed defects and incomplete coverage. After all runnable routes finish, report `BLOCKED` if any required evaluation remains incomplete; otherwise `FAIL` if any material defect remains; otherwise `PASS`. Include confirmed findings and blockers regardless of status.

Do not invoke `openai/concepts/code_refactoring/code_refactoring_prompt_router.md` or its wizard for ordinary active-turn review routing.

## Execution guards

- Review is analysis-only unless the user explicitly authorizes implementation or an automatic correction below applies.
- A correction limited to Planner plan/task files may be applied automatically through Planner's normal lifecycle and mutation rules.
- No-op, `README.md`, and test-file findings may be auto-fixed. Apply permitted automatic corrections only after all runnable selected reviews complete; restart Review after such a fix.
- `\REVIEW`, `review`, `audit`, `analyze`, `fix`, `refactor`, or discussion of a possible correction does not otherwise authorize a patch.
- When patching is explicitly authorized after a review, implement only the accepted correction and remain inside the active work-unit boundary.
- Prefer repo-specific findings and the smallest clean correction over generic advice or speculative redesign.
- Separate clear violations from weaker design and acceptable legacy seams when the selected owner requires that distinction.
- Report no meaningful findings explicitly when the evidence supports that result.

## Output

Apply each selected top-level route directly in order. Mention selected routes only when doing so clarifies ambiguity, multiple-owner use, prerequisite order, or a blocked required source.
