# Grilling Context Reduction Plan

State: active

## Objective

Materially reduce the always-loaded size and execution surface of `openai/skills/grilling/SKILL.md` without weakening Grilling's design-tree/frontier behavior, governing-document discipline, Planner composition, shared-understanding gate, or `skill_type: workflow` ownership.

## Scope

- Treat the current 10,047-byte `SKILL.md` as the baseline.
- Prefer a smaller hot-path Grilling kernel plus conditionally loaded package-local support owners only when a real cold-path boundary improves retrieval and execution.
- Preserve one canonical owner for every load-bearing rule; extraction must not create paraphrased duplicate doctrine.
- Keep Planner lifecycle/execution authority, Scope delegation authority, Chat Context materialization ownership, and skill-maintenance synchronization boundaries intact.
- Do not pre-commit to helper filenames, helper count, or a target byte count before the extraction contract is settled.
- Preserve unrelated repository dirt; staging and commit are outside this plan unless separately authorized.

## Planning mode

Agile.

Recovery contract:

- Maintain the current plan-level work unit through `openai/concepts/planner_work_unit_lifecycle__sot.md`.
- Keep at most one nonterminal plan-level work unit.
- Run the current work unit using XP project-management and coding practices; for code changes, use TDD to drive the smallest real working slice, then let its observed behavior expose the next problem worth solving.
- After that unit reaches `State: completed | cancelled`, route through `openai/skills/planner/agile_plan_mode.md`.
- Then either finish because the objective is satisfied or add exactly one next plan-level work unit derived from current evidence.
- Later plan-level work units remain absent until that gate derives one from current evidence.

## Roadmap

- [ ] STEP-01 — Settle the hot-path / cold-path extraction contract.

## Validation strategy

- Validate any proposed extraction against the current Grilling behavior contract rather than byte count alone.
- Measure the resulting always-loaded `SKILL.md` size and identify which branches now load conditionally.
- Run skill-maintenance conformance for activation, ownership, delegation, terminal result, operational type, and synchronized surfaces.
- Run the applicable LLM-document Review lenses before accepting the refactor.
- Treat behavior preservation, clearer routing, and reduced always-loaded context as the acceptance criteria; reject splits that merely move text without reducing common-path load or that add retrieval choreography to the hot path.

## Work units

### STEP-01 — Settle the hot-path / cold-path extraction contract

Stage: implementation_discussion
State: active
Depends on: none

#### Subject

Determine the smallest Grilling runtime kernel that must remain in `SKILL.md` on every invocation, and distinguish it from conditional branches that can move to package-local support owners without changing Grilling's owned result or making common execution depend on unnecessary extra reads.

The desired outcome is already settled: reduce always-loaded context materially while preserving Grilling semantics and fresh-chat reliability. File size is a trigger, not the design criterion; extraction must follow real execution/ownership boundaries.

#### Implementation

Current evidence supports conditional extraction as a plausible mechanism, but the exact split remains intentionally unresolved.

Accepted execution slice completed: provenance is non-runtime material. The former Grilling provenance section now lives package-locally at `openai/skills/grilling/PROVENANCE.md` with its meaning unchanged and is absent from `SKILL.md`.

Candidate cold-path areas still under discussion include fact/evidence investigation mechanics and long-running continuation/integration mechanics. The Planner discussion-entry check and the core design-tree/frontier/round/shared-understanding algorithm remain stronger candidates to stay hot because they define ordinary Grilling behavior or a common deterministic caller path.

Remaining implementation discussion must settle:
- which rules are hot-path invariants;
- which branches are genuinely conditional;
- whether each extracted branch earns a separate owner;
- the exact load trigger and return boundary for each helper;
- the validation needed to prove that the refactor reduces common-path context without semantic drift.

#### Status info

- Baseline `openai/skills/grilling/SKILL.md`: 10,047 bytes, about 100 lines.
- Current working-tree `SKILL.md` is 9,279 bytes after the accepted continuation-rule simplification and provenance relocation.
- `openai/skills/grilling/PROVENANCE.md` now carries the upstream/provenance note outside the runtime skill; no Grilling behavior or discovery metadata changed.
- Fact/evidence and continuation helper boundaries remain unresolved; the prior two-helper shape is still only a hypothesis.
- Completing this step still requires the remaining extraction contract to be settled before broader refactoring.

## Close readiness

Not eligible for close.

Unresolved blockers:
- STEP-01 has not settled the extraction contract.

Remaining work required before close:
- Complete the current work unit and let Agile Plan Mode derive any evidence-supported next work unit or objective completion.
