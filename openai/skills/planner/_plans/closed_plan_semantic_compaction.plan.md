# Closed Plan Future-Development Knowledge Reconciliation Plan

State: closed

## Objective

Add and validate Planner-owned `\PLAN \REC <repo-relative-closed-plan-path>` reconciliation so one committed closed plan yields future-development knowledge to maintained owners before historical residue is reduced.

The governing distinction is future-development usefulness versus history. Decision chronology, review ceremony, and routine validation transcripts have no intrinsic preservation value.

## Scope

This lane established:

- literal `\PLAN \REC` routing through `openai/skills/planner/SKILL.md`;
- `openai/skills/planner/closed_plan_reconciliation.md` as the canonical reconciliation procedure;
- target-scoped committed-closed-plan eligibility;
- strongest-owner promotion before residual reduction;
- lifecycle-minimum closed-plan residual semantics;
- prompt discoverability through `openai/wiki/prompt_library.md`.

Repository mutation, staging, and commit remain separately authorized.

## Durable lane state

- `openai/skills/planner/closed_plan_reconciliation.md` owns future-development classification, strongest-owner tests, promotion-before-reduction, target-scoped gating, and compaction semantics.
- `openai/skills/planner/SKILL.md` owns literal Planner routing and the report-only authorization corridor.
- `openai/concepts/planner_work_unit_lifecycle__sot.md` owns required closed-plan structure and lifecycle identity.
- `openai/wiki/prompt_library.md` owns command discoverability only.

## Validation strategy

Validate the route, reconciliation helper, target-scoped input gate, promotion-before-reduction behavior, lifecycle-valid residual structure, and focused Git isolation against the maintained owners above.

## Work units

### STEP-01 — Settle the future-development knowledge contract

Stage: final_review
State: completed
Depends on: none

#### Subject

Define what closed-plan reconciliation preserves and distinguish future-useful reasoning from historical decision narration.

#### Implementation

The maintained contract now lives in `openai/skills/planner/closed_plan_reconciliation.md`: preserve knowledge only when losing it could plausibly cause regression, rediscovery, boundary violation, or loss of a material condition; otherwise treat it as historical residue subject to lifecycle requirements.

#### Status info

Completed. The future-development classifier replaced provenance preservation as the governing reconciliation criterion and was validated through the bearish fallback-removal reconciliation fixture.

### STEP-02 — Implement and validate Planner `\PLAN \REC`

Stage: final_review
State: completed
Depends on: none

#### Subject

Implement the Planner route, reconciliation helper, discoverability surface, and mutation boundaries for the settled contract.

#### Implementation

`openai/skills/planner/SKILL.md` routes `\PLAN \REC`; `openai/skills/planner/closed_plan_reconciliation.md` owns reconciliation behavior; `openai/wiki/prompt_library.md` exposes the command. Plain reconciliation is report-only, while patch, stage, and commit authorization remain separate.

#### Status info

Completed. Route, helper behavior, target-scoped gating, owner promotion, residual compaction, prompt discoverability, and mutation isolation were validated before closure.

## Close readiness

Close-ready at closure: STEP-01 and STEP-02 were terminal, the objective was satisfied, and no unresolved dependency or remaining lane work remained.

## Closure evidence

- Closure reason: the two planned work units completed final review and the Planner reconciliation objective was satisfied.
- Remaining-work outcome: none in this lane.
- Primary close set: `openai/skills/planner/SKILL.md`, `openai/skills/planner/closed_plan_reconciliation.md`, `openai/wiki/prompt_library.md`, and this plan.
- Close validation: Planner routing, future-development classification, target-scoped input gating, promotion-before-reduction, lifecycle-valid residual behavior, and Git isolation passed.
- Dependency reconciliation: no unresolved `Depends on` edges remained.
