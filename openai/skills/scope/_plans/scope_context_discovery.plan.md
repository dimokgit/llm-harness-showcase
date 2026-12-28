# Scope Context Discovery Plan

State: closed

## Objective

Implement the user-confirmed Q1–Q36 Scope context-discovery design as one coherent change without reopening settled subject or implementation decisions. Scope must dynamically discover every materially applicable Scope-local context module (`0..N`) after resolving the real task boundary and before Evidence, while preserving Scope workflow authority, explicit `\SCOPE \PLUG` subject ownership, existing result shape, and fail-visible behavior.

## Scope

This plan is the durable Planner owner for the settled implementation outcome from the completed Grilling session on 2026-09-08.

Implementation is intentionally limited to this exact six-file boundary:

1. `openai/skills/scope/SKILL.md`
2. `openai/skills/scope/context_registry.md`
3. `openai/skills/scope/context_registry_generator.md`
4. `openai/skills/scope/context/llm_program.md`
5. `openai/skills/scope/context/prompt_instruction_packet.md`
6. `openai/tests/scope_context_discovery_test.md`

The Planner container itself is durable lane state and is not part of that six-file implementation boundary.

Non-goals unless patch-time evidence proves that an existing maintained claim actually changes:

- do not change `openai/skills/skills_registry.md`;
- do not change `openai/skills/skills/maintenance.md`;
- do not change `openai/skills/README.md`;
- do not change skill-type materialization;
- do not change wiki routing;
- do not change PIP taxonomy or the PIP processor;
- do not mirror existing Plug aliases merely for symmetry;
- do not add test-only production switches, alternate context roots, temporary live-package corruption, vector search, keyword gates, ranking, fixed top-k selection, tags, triggers, or discovery authority metadata.

Implementation was explicitly authorized and executed across the settled six-file boundary. A narrow Q26 receipt defect found by the first canonical round was corrected inside that boundary. The corrected candidate passed the fresh dedicated ten-case acceptance gate, all unchanged Scope regressions, boundary review, and final review. STEP-01 is complete and the lane is ready for the already-authorized close/commit transaction.

## Planning mode

Predefined.

Current evidence already establishes one independently necessary change story: implement the settled context-discovery behavior across its package-local runtime, generated metadata, two real context adapters, and dedicated acceptance benchmark. The production and benchmark files are one coherent acceptance boundary rather than independent plan-level work units.

## Settled implementation contract

Q1–Q36 remain settled with no open subject-design question. Canonical validation exposed one post-implementation receipt defect, which was corrected and revalidated without reopening or rewriting the settled design; the pre-fix failure remains preserved in STEP-01 as historical evidence.

### Purpose, candidate universe, and authority

- Dynamic context discovery exists to prevent **coverage failure**: Scope must not miss materially applicable specialized context merely because the caller does not know it exists or does not know to `\PLUG` it.
- The automatic candidate universe is only authoritative Scope-local modules under `openai/skills/scope/context/*.md`; that directory is reserved for discoverable Scope context modules.
- Automatic discovery is **context-only**. It may sharpen Scope judgment and criteria but must not establish a new subject owner, change the invoked Scope command or operation, change workflow authority, or change the result contract.
- Explicit `\SCOPE \PLUG` remains the stronger subject-owner mechanism and coexists with automatic discovery.
- Governing constraints and explicit subject owners win conflicts. Material conflicts with discovered context must be surfaced. Discovered modules do not gain override authority over each other.
- Selection cardinality is every materially applicable distinct module, `0..N`, with no fixed top-k.

### Discovery timing and recomputation

- Insert one canonical `2. Discover context` workflow step immediately after current Scope task-boundary resolution and before Evidence.
- Discover only after Scope has resolved the real task boundary, actors/artifacts, constraints, and mode sufficiently to judge applicability.
- Recompute the active set only when the resolved task/subject boundary materially changes such that the applicable Scope-local context set could plausibly differ.
- Ordinary new evidence inside the same settled task does not itself trigger rediscovery.
- A material task/subject change does not restart Scope from scratch merely because the applicable set changed.

### Registry and semantic selection

- `openai/skills/scope/context_registry.md` is generated package-local discovery metadata.
- Registry rows contain exactly `name + path + description`.
- `name` and `description` are copied verbatim from authoritative module frontmatter; `path` is the exact repo-relative module path.
- Discovery uses only those three fields. Required PIP metadata on the Markdown artifacts must not become a discovery cue.
- Scope reads the complete registry and lets the LLM select every materially applicable distinct module directly from the complete metadata surface.
- No vector/embedding prefilter, keyword gate, tags, priorities, trigger lists, ranking, authority levels, context type field, or fixed candidate limit.

### Runtime freshness and failure policy

- Once per assistant invocation, read the registry and compare its path set exactly against the live `openai/skills/scope/context/*.md` path set before semantic selection.
- Registry/live membership or path drift => **STOP and report** before selection.
- Runtime membership validation need not reread every module frontmatter; maintenance/generation owns exact metadata synchronization.
- Runtime must never repair or regenerate the registry as recovery.
- If a selected materially applicable module is missing or unreadable, **STOP and report** rather than continue without it.

### Invocation-local context state

Use separate invocation-local state:

```text
registry_snapshot = validated current registry
loaded_context = {}
selected = every materially applicable registry entry, 0..N
load every selected module not already loaded or STOP
active_context = selected
```

On a material boundary change:

```text
next_selected = recompute against the same validated registry snapshot
load every newly needed module not already loaded or STOP
active_context = next_selected
semantically deactivate loaded_context - active_context
```

- Previously loaded content may be reused if its module later becomes active again; no ceremonial reread is required within the same invocation.
- Dropped modules remain physically present in prior model context but are semantically inactive and must not govern later judgments.
- If already-read inactive context creates a concrete correctness conflict that cannot be reliably neutralized, **STOP and report the limitation** rather than pretend token erasure occurred.
- A later assistant invocation re-enters discovery against then-live registry/modules. Do not add durable cross-turn `loaded_context` or `active_context` machinery.

### Dependency and recursion boundary

- No implicit recursive discovery and no authority inheritance.
- Every Scope-local module enters only through the same `0..N` material-applicability decision.
- A selected module may follow an explicit materially necessary dependency/reference under that artifact's existing source/authority rules.
- A referenced artifact does not thereby become discovered context, subject owner, or workflow authority.

### Initial authoritative context modules

Seed exactly two real adapters:

`openai/skills/scope/context/llm_program.md`

```yaml
name: llm_program
description: Use when Scope's resolved task materially depends on evaluating an assistant-facing instruction system or behavior-bearing instruction section as an LLM program, including its entry, flow, boundaries, or probabilistic readability.
```

Its body stays thin and bridges to `openai/concepts/llm_program__sot.md`; it must not copy canonical LLM-program definitions.

`openai/skills/scope/context/prompt_instruction_packet.md`

```yaml
name: prompt_instruction_packet
description: Use when Scope's resolved task materially concerns whether an assistant-operational Markdown artifact is a Prompt Instruction Packet, its PIP type, shared metadata, activation, scope, priority, or PIP-family conformance.
```

Its body stays thin and bridges to `openai/concepts/prompt_instruction_packet__sot.md`; when PIP subtype classification is material, follow that owner's delegated taxonomy source rather than copying taxonomy locally.

Do not initially create automatic context adapters merely to mirror existing `codebase_design` or `code_review` Plug aliases.

### PIP conformance of new Markdown artifacts

The Q18/Q22 minimal-metadata rule constrains only the discovery schema, not complete PIP frontmatter.

- Context adapters: `pip_type: REFERENCE`, `pip_scope: per_task`, `pip_priority: supporting`, with repository-required shared metadata and positive `reference_sot` pointers where established.
- `context_registry.md`: `pip_type: REFERENCE`, `pip_scope: per_task`, `pip_priority: supporting`, with required shared metadata.
- `context_registry_generator.md`: `pip_type: RUNBOOK`, `pip_scope: per_task`, `pip_priority: governing`, `activation: workflow_event`, with required shared metadata.
- `scope_context_discovery_test.md`: `pip_type: EVAL`, `pip_scope: per_task`, `activation: manual`, with required shared metadata.
- Conditional PIP metadata is emitted only when its condition is positively established; do not invent values.

### Registry generation and maintenance

- `openai/skills/scope/context_registry_generator.md` is a package-local pure LLM + Local Repo maintenance workflow.
- Enumerate every live `openai/skills/scope/context/*.md` module, sort by repo-relative path, read complete frontmatter, require exactly one non-empty `name` and one non-empty `description`, require unique names and paths, and emit only `name + path + description`.
- Before treating generation as successful, require exact live membership and exact verbatim `name`/`description` projection.
- Membership/path/name/description/applicability changes require regeneration and exact validation in the same maintenance change.
- A body-only module change that leaves applicability unchanged does not require regeneration.
- Ordinary Scope runtime detects drift and stops; it never invokes the generator for recovery.
- Add one small package-local maintenance hook to `openai/skills/scope/SKILL.md` stating this regeneration dependency. Do not duplicate the runtime discovery algorithm in that hook.

### Scope runtime ownership and receipts

- `2. Discover context` in `openai/skills/scope/SKILL.md` is the single canonical owner of registry validation, `0..N` semantic selection, loading/STOP behavior, `loaded_context`/`active_context`, precedence/conflict handling, recomputation/deactivation, contamination blocker behavior, and invocation-local lifetime.
- Elsewhere in Scope add only minimum integration hooks.
- Emit a `Context:` field inside the existing Scope receipt only when `active_context` is non-empty:

```text
Context: [<active module paths>]
```

- When `active_context` is empty, omit the `Context:` field entirely; do not substitute `Context: none` or another empty-context paraphrase. Do not emit rejected candidates, a discovery trace, a new top-level discovery section, or misclassify discovered context as Evidence.
- Material set changes, conflicts, and blockers surface through existing Scope receipt/reporting surfaces where they affect the result.
- Scope's dominant owned result remains a completed evidence-backed result; `skill_type: workflow` remains unchanged.

### Dedicated acceptance benchmark

Create one self-contained `openai/tests/scope_context_discovery_test.md` EVAL artifact. Do not pre-split fixtures, evaluator, results, or package files.

Normal paths run end-to-end against the real candidate Scope package. Destructive/error branches use explicit synthetic already-observed-state fixtures; Scope must treat those supplied filesystem/read outcomes as observed and must not inspect or mutate live repository state for those cases. A separate read-only real-package preflight proves healthy registry/module membership and exact generated projection.

The benchmark must cover:

- exact zero applicable modules;
- exactly one expected adapter;
- exact multiple-adapter selection;
- oblique/incidental-vocabulary false-positive rejection;
- explicit `\PLUG` plus discovered-context coexistence;
- governing/explicit subject-owner conflict precedence and conflict surfacing;
- registry/live membership drift => STOP;
- selected module unreadable/missing => STOP;
- material boundary change adds/removes applicable modules;
- ordinary evidence changes inside the same task do not rediscover;
- dropped modules no longer govern later judgment;
- previously loaded modules may reactivate without ceremonial reread;
- irreconcilable inactive-context contamination => STOP/report limitation;
- explicit dependency following without recursive discovery or authority transfer;
- non-empty Context receipt and existing result-shape preservation.

Every dedicated canonical case is mandatory. Exact semantic-selection cases must match the expected adapter set. Every authority/state/dependency/failure/receipt predicate must pass. Run each canonical case once in a fresh chat under fixed model/project/settings. Investigation reruns remain separate evidence and cannot replace a failed canonical run.

Keep existing `openai/tests/scope_skill_test.md` and `openai/tests/scope_skill_nugget_receipt_test.md` unchanged and rerun them as regressions under their existing acceptance contracts.

## Work units

### STEP-01 — Implement and validate Scope context discovery

Stage: final_review
State: completed
Depends on: none

#### Subject

Implement the settled Scope-local dynamic context discovery mechanism in `openai/skills/scope/`: complete-registry semantic `0..N` selection, fail-visible live-membership validation, invocation-local active/loaded context semantics, two thin authoritative context adapters, package-local registry maintenance, and a dedicated non-mutating acceptance benchmark. The work exists to eliminate Scope specialized-context coverage failures while preserving explicit Plug subject ownership and Scope's workflow/result authority.

#### Implementation

Implemented the settled mechanism across exactly the six files in `## Scope`: Scope now owns one canonical `2. Discover context` runtime step plus the minimal receipt/maintenance hooks; the package contains a generated `name + path + description` registry, a maintenance-only generator, the two thin `llm_program` and `prompt_instruction_packet` adapters, and one dedicated EVAL benchmark.

The pre-fix canonical round exposed one narrow receipt defect: when `active_context` was empty, CASE-01 and CASE-04 both emitted `Context: no Scope-local context modules apply.`. Cause attribution found the canonical Report owner was correctly placed, but its wording stated the non-empty inclusion rule plus only a literal `Context: none` prohibition, leaving a paraphrased empty `Context:` field as a compliant-looking path. The correction stays inside settled Q26: Scope now emits `Context:` only for non-empty `active_context` and explicitly omits the field entirely when empty; the benchmark evaluator now states the same acceptance condition without weakening it.

#### Status info

- Q1–Q36 remain settled; the pre-fix CASE-01/04 failures are preserved as evidence against the pre-fix candidate and are not retroactively relabeled.
- The Q26 correction stayed inside the six-file implementation boundary and changed only Scope Report wording plus evaluator clarity; no new mechanism, taxonomy, owner, or discovery behavior was introduced.
- Post-fix package preflight PASS: live context membership and registry projection match exactly.
- Fresh post-fix dedicated benchmark PASS 10/10 under fixed Coder/High settings; both empty-context cases omitted the `Context:` field entirely, and all selection/authority/state/failure/dependency predicates passed.
- Unchanged regressions PASS: `openai/tests/scope_skill_test.md` core cases 8/8 and PLUG checks 4/4; `openai/tests/scope_skill_nugget_receipt_test.md` PASS.
- Boundary review PASS: exactly the settled six implementation/test files are in the change story; no test-only production seam was added; unrelated worktree dirt remains outside the lane.
- Skill-maintenance review PASS: Scope remains `skill_type: workflow`; top-level `name`/`description` are unchanged, so no global skills-registry, README, wiki-routing, or materialization synchronization is required.
- Final review PASS with no meaningful findings: discovery runtime doctrine has one canonical owner, adapters remain thin, Plug authority is preserved, registry drift remains fail-visible with no repair path, PIP metadata/classifications conform, and the exact empty-context receipt rule is fresh-reader explicit.
- Git index remains clean before closure; staging/commit is reserved for the authorized Close Gate transaction.

## Validation strategy

Validation is part of STEP-01's lifecycle, not a separate plan-level work unit.

Required validation corridor after authorized implementation:

1. **Read-only package preflight:** prove live `context/*.md` membership exactly equals registry paths and every registry `name`/`description` exactly matches authoritative module frontmatter.
2. **PIP conformance:** verify required PIP metadata and the accepted REFERENCE/RUNBOOK/EVAL classifications without allowing PIP fields to become discovery cues.
3. **Dedicated benchmark:** run every canonical case in `openai/tests/scope_context_discovery_test.md` once in a fresh chat under fixed settings; every case is mandatory and exact-selection sets must match.
4. **Regression benchmarks:** rerun unchanged `openai/tests/scope_skill_test.md` and `openai/tests/scope_skill_nugget_receipt_test.md` under their existing acceptance contracts.
5. **Boundary review:** verify the final implementation diff is one coherent story, contains the exact six intended implementation files unless concrete governing evidence forced a documented loopback, introduces no test-only production seams, and leaves Scope classified as `workflow`.
6. **Final review:** verify no stale duplicate runtime doctrine, no copied canonical LLM/PIP doctrine in adapters, no silent Plug authority change, no hidden registry repair path, and no unresolved implementation deviation.

Any validation result that shows the accepted mechanism is wrong returns STEP-01 to `implementation_discussion`; incomplete execution returns it to `execution`. Do not repair by silently changing settled design or widening scope.

## Close readiness

Eligibility: ready to close.

Current blocker: none. The corrected candidate passed the dedicated benchmark, unchanged regressions, boundary review, skill-maintenance review, and final review.

Remaining work before close: none.

## Closure evidence

- Closure reason: STEP-01 reached `Stage: final_review; State: completed`, the settled Q1–Q36 Scope-context-discovery objective is implemented, and every required validation/review gate passed.
- Remaining-work outcome: no work remains inside this lane; unrelated worktree changes and later lanes remain outside this closure.
- Primary close set: `openai/skills/scope/SKILL.md`, `openai/skills/scope/context_registry.md`, `openai/skills/scope/context_registry_generator.md`, `openai/skills/scope/context/llm_program.md`, `openai/skills/scope/context/prompt_instruction_packet.md`, `openai/tests/scope_context_discovery_test.md`, and this plan container.
- Close validation: package preflight PASS; corrected dedicated benchmark PASS 10/10; unchanged Scope core regressions PASS 8/8; PLUG checks PASS 4/4; nugget-receipt regression PASS; boundary, skill-maintenance, final, documentation-reconciliation, and stale-plan retention reviews PASS.
- Dependency reconciliation: the target contains zero live `Depends on` edges, so pre-close reconciliation required no mutation; post-close dependent-container reconciliation remains the Close Gate follow-up after primary HEAD verification.
