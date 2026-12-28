---
pip_type: STANDARD
pip_scope: per_task
pip_priority: governing
llf_profile: executable_complex
standard_id: llm_friendly_file_size
version: v3
last_pip_update: 2026-06-28
title: LLM-Friendly Source File Size — SoT
status: active
source_reference: repo-maintained concept standard for LLM-friendly file sizing and repo-context hygiene
---

# LLM-Friendly Source File Size — SoT

## Real purpose

Define how this repo should think about source-file size and nearby repository structure when the reader and maintainer may be an LLM-assisted coding agent.

This standard exists to prevent two opposite failures:
- treating file length as irrelevant because modern tools can search large repos, and
- enforcing a mechanical line-count rule that splits cohesive code into worse fragments.

The goal is not smaller files for their own sake. The goal is code units and repo guidance that an LLM can retrieve, understand, patch, and validate with fewer wrong assumptions.

## What it is

This is a concept Source of Truth for LLM-friendly source-file sizing and adjacent repo-structure practices.

It gives heuristic size bands, split signals, exception rules, review questions, repo-discovery guidance, and context-packing guidance for source files, instruction files, and patches.

Use it when designing new modules, reviewing large files, deciding whether a refactor should split a file, writing repo guidance for AI-assisted maintenance, or deciding how much context an agent should load for a code task.

## What it is not

This standard is not:
- a build-breaking lint rule
- a universal industry LOC limit
- a mandate to split files mechanically at a fixed line count
- a generic AI coding style guide
- a tool endorsement list
- a substitute for cohesion, ownership, typing, tests, or architecture
- a reason to churn stable generated files or lookup tables
- a license to over-architect small modules into many tiny files
- permission to replace source-owner documents with generated repo packs

## Scope boundary

Use this standard for:
- source files maintained by humans or LLM agents
- repo instruction files that load into agent context
- architecture or onboarding docs that help agents route work
- refactor planning where file size increases edit risk
- code-review comments about LLM maintainability
- deciding whether a large file should become multiple semantic units
- deciding whether a prompt/retrieval pack should summarize or include raw files

Do not use this standard to judge:
- generated files
- vendored files
- lock files
- machine-produced snapshots
- large static data tables with no behavioral complexity
- one-off diagnostic output artifacts
- exported prompt packs that are not maintained as source documents

Those files may still be large. They should be excluded from ordinary maintainability pressure unless they are being hand-edited or routinely patched by an LLM.

## Core thesis

There is no authoritative universal LOC number for LLM-friendly source files.

The useful rule is a bounded heuristic:
- prefer files small enough that the whole behavioral unit can fit in one focused read,
- large enough that related behavior stays together,
- shaped so edits land near the relevant tests, contracts, and invariants,
- and supported by repo-discovery material that tells agents where the real authority lives.

Line count is a smoke alarm, not a verdict.

## Working size bands

Use actual maintained code lines as the rough unit. Ignore blank lines and ordinary comments when doing a quick mental estimate. Count docstrings and long embedded examples when they carry behavior, rules, or contract meaning.

### Normal band: 150–500 actual code LOC

This is the preferred range for ordinary source files.

A file in this band is usually small enough for an LLM to read in one pass and large enough to keep a cohesive unit together.

Do not split a cohesive 400-line file only because it is near the upper half of the normal band.

### Watch band: 500–1,000 actual code LOC

A file in this band deserves a split review.

The review question is not "how do we cut this down?" The review question is:

> Are there two or more semantic units here that change for different reasons?

If yes, split along the real ownership boundary. If no, leave it together and improve local navigation, sectioning, tests, or helper extraction only where it reduces risk.

### LLM-hostile band: 1,000+ actual code LOC

A hand-maintained source file above about 1,000 actual code LOC should be treated as LLM-hostile by default.

LLM-hostile means an agent is more likely to:
- miss a local invariant,
- patch only one of several duplicate paths,
- retrieve the wrong section,
- create broad noisy diffs,
- or validate the wrong behavior.

This is not an automatic split mandate. It is a demand for an explicit reason to keep the file together.

Good reasons may include:
- generated or machine-maintained content,
- a stable declarative registry,
- a single parser or grammar where splitting would obscure control flow,
- a cohesive compatibility matrix,
- or a temporary migration file with a planned retirement path.

## High-signal code structure

LLM-friendly files are not only short. They are easy to interpret from partial context.

Prefer:
- one core responsibility per file;
- explicit public APIs and typed data shapes;
- descriptive variable, function, class, and module names;
- explicit imports instead of wildcard imports;
- local contracts near the code that depends on them;
- clear boundaries between IO, orchestration, policy, and pure transforms;
- code skeletons that still tell a useful story when function bodies are collapsed;
- local tests, docs, or validation pointers that an agent can discover quickly.

Avoid:
- kitchen-sink `utils`, `helpers`, or `common` files that collect unrelated behavior;
- implicit control flow that requires multi-file tracing for ordinary edits;
- clever micro-optimizations that obscure the main invariant;
- broad files where unrelated public APIs change for unrelated reasons;
- duplicate normalization or error-handling paths spread across one giant file.

A file can be below the normal LOC band and still be LLM-hostile if its ownership is vague or its dependencies are hidden.

## Repository discovery files

Instead of forcing an agent to scan raw files blindly, provide small, durable routing surfaces when the toolchain supports them.

Useful discovery surfaces may include:
- `README.md` for repo or subtree orientation;
- `SKILL.md` when a subtree is an executable skill package;
- package-local architecture or usage docs that point to real implementation owners;
- module headers that point to local specs, usage docs, and tests.

Discovery files should tell an agent:
- what this repo or subtree does;
- where source owners live;
- which instructions are broad versus path-specific;
- how to validate common changes;
- which generated, vendored, or snapshot files should not be hand-edited;
- which docs are orientation only and which docs are authoritative.

Do not dump every convention into one always-on discovery file. Long always-on instructions create context tax and increase the chance that relevant rules compete with stale or unrelated rules.

A discovery file should be a map, not a duplicate repo. It should route to source owners instead of becoming a stale copy of them.

## Instruction-file guidance

Instruction files are different from source files because they are often loaded into every request or into broad agent contexts.

Prefer concise, scoped instruction files.

Use broad instruction files only for rules that truly apply across the repo. Put path-specific, language-specific, or workflow-specific rules in narrower files when the tool supports scoping.

Good instruction files are:
- short enough to remain active in context;
- specific enough to prevent wrong behavior;
- fresh enough that agents can trust them;
- explicit about source-owner boundaries;
- free of stale meeting residue or one-off task details.

A longer instruction file can be acceptable when it is well structured and actively maintained, but length alone does not prove quality. Treat structure, freshness, and conflict control as more important than raw brevity.

## Prompt packing and repository compression tools

Tools that pack or summarize a repository can help an LLM work inside token limits. Examples of repository-packing tools include Gitingest, Repomix, and llmcat.

Use these tools as context transport, not as source authority.

A good repo pack:
- preserves file paths and boundaries;
- makes source-owner documents visible;
- keeps generated and vendored noise out by default;
- includes enough signatures, schemas, and headings for routing;
- avoids flattening unrelated files into an indistinguishable wall of text;
- is refreshed from live repo state instead of treated as durable truth.

A repo pack should not replace:
- live source files;
- maintained SoTs;
- local specs and usage docs;
- test results;
- git status and diffs;
- explicit user instructions.

When a pack conflicts with live repo state, live repo state wins.

## Patch-size guidance

Prefer patches that are small enough to review as one true story.

For LLM-assisted work, a patch is more reliable when:
- the changed files are few,
- the changed lines are localized,
- the validation target is clear,
- and the diff does not mix mechanical movement with behavior change.

Use these patch-size heuristics:
- under 50 changed lines: usually easy to inspect
- 50–150 changed lines: normal focused patch range
- 150–500 changed lines: review carefully for mixed concerns
- 500+ changed lines: split unless the change is mechanical, generated, or has a strong single-story reason

These are review heuristics, not pass/fail rules.

## Split signals

A large file is ready to split when at least one of these is true:
- unrelated public APIs live in the same file
- IO, orchestration, policy, and pure transforms are tangled together
- tests repeatedly need to patch private internals to reach one behavior
- changes to one section often require reading distant sections
- duplicate error handling or normalization appears in multiple places
- one file owns multiple lifecycles, protocols, or external systems
- the file has several stable section headings that already behave like separate modules
- a retrieval/search agent repeatedly lands in the wrong section for the task
- a simple behavioral change requires reading more unrelated code than related code

Prefer splits that create clearer ownership, not just shorter files.

## Do-not-split signals

Do not split only because a file crossed a line-count threshold when most of these are true:
- the file has one coherent public role
- helpers are private and only meaningful inside that role
- splitting would create circular imports or fake abstraction layers
- tests already cover the file at the right behavioral boundary
- the file is long because of stable declarative data, not tangled logic
- a reader can understand the file by reading top-to-bottom once
- the file's local sections are easy to navigate and rarely change independently

A slightly long cohesive file is better than five tiny files that hide one behavior behind navigation noise.

## Preferred split boundaries

When a split is justified, prefer these boundaries in order:

1. Public API or protocol boundary.
2. External dependency boundary such as filesystem, network, broker, clock, database, UI runtime, or subprocess.
3. Pure policy or reducer boundary that can be tested without IO.
4. Adapter boundary that translates external payloads into typed internal shapes.
5. Static declarative registry or schema boundary.
6. Test-helper or fixture boundary.

Avoid boundaries based only on:
- alphabetic grouping,
- arbitrary line count,
- generic `utils` buckets,
- or temporary convenience during a patch.

## LLM-friendly file checklist

Before accepting a new or refactored source file, ask:
- Can the file's purpose be summarized in one sentence?
- Does the file have one main reason to change?
- Can an agent patch the likely hot path after reading one focused slice?
- Are public contracts, invariants, and failure modes near the code that depends on them?
- Are tests or validation paths discoverable from the file, local docs, or nearby test names?
- Would splitting reduce hidden coupling, or only move lines around?
- Would keeping it together force future agents to read unrelated behavior?
- Would a code skeleton still reveal the important public shape?
- Can repo search retrieve the right section without excessive false positives?

## LLM-friendly repo-context checklist

Before accepting a repo instruction or discovery file, ask:
- Is this file authoritative, orienting, or just supporting context?
- Does it point to source owners instead of duplicating them?
- Is the instruction broad enough to justify always-on placement?
- Would a narrower path-scoped file reduce context tax?
- Are validation commands concrete and current?
- Are generated, vendored, and lock-file exceptions explicit?
- Would a fresh-chat agent know what not to touch?
- Is stale conversation residue kept out?

## Relationship to existing repo standards

This standard supports, but does not replace:
- `openai/concepts/llm_document_clarity.md` for LLM-intended document clarity,
- `openai/concepts/llm_first_rule_type__sot.md` for LLM-first rule shape,
- `openai/concepts/code_refactoring/code_refactoring.md` for typed seams, observer hooks, replay, and refactor shape.

When those standards conflict with a mechanical reading of this one, prefer the subject-specific standard and treat file size as a secondary maintainability signal.

Use wiki route maps for routing and orientation only. Wiki surfaces should point to source owners instead of becoming source owners themselves.

## Evidence notes

Public AI-coding guidance supports the general direction but not a universal source-file LOC cap.

Relevant public guidance as of 2026-06-13 supports these themes:
- Keep instruction files concise, scoped, and path-aware when possible.
- Break complex work into smaller steps.
- Provide the right context instead of flooding the model with raw repository content.
- Use repository-level discovery files to orient agents quickly.
- Prefer strong names, explicit imports, typed shapes, and skeleton-readable code.
- Treat repository-wide edits as a planning/context problem because whole repositories can be too large to fit directly into prompts.
- Treat instruction files as software-engineering artifacts; adding them does not automatically improve agent outcomes.
- Use packing tools for transport when useful, but do not let generated packs become authority.

Interpretation:
- The evidence supports concise, scoped, cohesive context.
- It supports repo maps and packing tools as practical aids.
- It does not support a hard universal LOC number.
- Therefore this standard uses warning bands and split-review heuristics rather than a strict lint gate.

Reference URLs:
- https://code.visualstudio.com/docs/agents/best-practices
- https://code.visualstudio.com/docs/agent-customization/overview
- https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions
- https://arxiv.org/abs/2309.12499
- https://arxiv.org/abs/2606.13449
- https://arxiv.org/abs/2602.14690
- https://www.honeycomb.io/blog/how-i-code-with-llms-these-days
- https://workos.com/blog/context-is-king-tools-for-feeding-your-code-and-website-to-llms
- https://discuss.huggingface.co/t/best-practices-for-coding-llm-prompts/164348
- https://pieces.app/blog/10-prompt-engineering-best-practices
- https://buildwithfern.com/post/how-to-write-llm-friendly-documentation
- https://medium.com/@djangoist/how-to-create-accurate-llm-responses-on-large-code-repositories-presenting-cgrag-a-new-feature-of-e77c0ffe432d
- https://cismography.medium.com/structuring-projects-and-configuration-management-for-llm-powered-apps-3c8fc6e0cc93
- https://fast.io/resources/llm-context-management-strategies/
- https://github.com/jbellis/llmap
- https://arxiv.org/html/2503.22625v1
- https://news.ycombinator.com/item?id=41389185
- https://www.youtube.com/watch?v=IfZAv0OiPqY&t=21
- https://dev.to/sudo_overflow/making-your-documentation-ai-friendly-a-practical-guide-2h1f
- https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- https://www.mintlify.com/blog/ai-documentation-trends-whats-changing-in-2025
- https://arxiv.org/html/2512.02567v1
- https://www.appbuilder.dev/blog/code-flexibility
- https://nandakishorej8.medium.com/emerging-architecture-for-generative-ai-on-textual-data-a71aaea0087f
- https://arxiv.org/html/2505.12697v1
- https://lobehub.com/mcp/mykhlv-tokpack
- https://www.youtube.com/watch?v=wnpbZPhlbO8&t=3
- https://repomix.com/
- https://github.com/everestmz/llmcat
- https://github.com/yamadashy/repomix

## Minimal decision rule

If a hand-maintained source file is above 500 actual code LOC, review it for semantic split points.

If it is above 1,000 actual code LOC, require an explicit keep-together reason or a split plan.

Never split without improving ownership, retrieval, reviewability, or validation.

If a repo instruction, discovery, or packing artifact grows large, review whether it should route to source owners instead of absorbing their content.


