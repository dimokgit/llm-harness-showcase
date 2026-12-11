# Planner Close Document Reconciliation Plan

State: closed

## Objective

Make `\PLAN \CLOSE <repo-relative-container-path>` verify that the lane's maintained documentation graph is complete, current, and correctly linked before it mutates the target to `State: closed` or creates the primary close commit. The gate must catch missing contract updates, stale competing documentation, absent reciprocal links, and unjustified new-document proposals without turning closure into an unbounded repository-wide documentation review.

## Planning mode

Agile.

Recovery contract:

- Maintain the current plan-level work unit through `openai/concepts/planner_work_unit_lifecycle__sot.md`.
- Keep at most one nonterminal plan-level work unit.
- After that unit reaches lifecycle completion, route through `openai/skills/planner/agile_plan_mode.md`.
- Then either finish because the objective is satisfied or add exactly one next plan-level work unit derived from current evidence.
- Later plan-level work units remain absent until that gate derives one from current evidence.

## Scope

- `openai/skills/planner/close_gate.md` as the closure-transaction owner.
- `openai/skills/planner/SKILL.md` only when routing or output obligations require a thin update.
- The relationship between the complete accepted lane result, maintained documents, reciprocal links, and the primary closure commit-set.
- Mandatory delegation to `openai/skills/scope/SKILL.md` for deep, target-bounded documentation analysis.
- Close behavior when Scope finds any required document update, creation, or link amendment.
- Focused static and route-trace validation for the new close prerequisite.

## Non-goals

- Do not make Close Gate invoke the literal `\SCOPE` command or depend on recent chat wording.
- Do not scan or review every repository document on every close.
- Do not let documentation discovery reopen settled behavior without a concrete contradiction.
- Do not auto-create speculative architecture, usage, handoff, or historical documents merely because a nearby file exists.
- Do not weaken exact close targeting, dependency reconciliation, terminal-step requirements, Git isolation, commit-effect classification, or HEAD verification.
- Do not move documentation ownership into Planner; maintained source documents and component instructions continue to own their content.

## Controlling evidence

- Before this patch, `openai/skills/planner/close_gate.md` required linked task/note finalization and mentioned an adjacent-artifact audit, but it did not require Scope-backed maintained-document reconciliation.
- Repo instructions require material behavioral contract changes to update linked documentation in the same change set or record explicit drift.
- The closed `daily_historical_bar_calendar_boundary_repair` lane passed its former close gate, but a subsequent Scope audit found a stale normative all-secTypes `endDateTime=""` claim, a historical memorandum still presenting authoritative/next-plan wording, and missing reciprocal links. Those fixes required a second post-close commit.
- The lifecycle source treats docs accompanying one coherent behavior as part of the same independently reviewable change story rather than a separate work unit merely because they are Markdown files.
- The implemented prerequisite delegates the deep analysis to Scope while bounding it to the exact target, complete accepted lane result, relevant implementation surfaces, and maintained document/link state.

## Accepted close contract

Before applying the planner close-set, Close Gate must use `openai/skills/scope/SKILL.md` to check whether the complete accepted lane result requires any other maintained document to be updated, created, or linked.

Accepted behavior:

- run Scope after terminal-step integrity and complete accepted lane-result derivation;
- do not treat the target or linked planner close-set as additional document work;
- continue only when Scope finds no required document work;
- otherwise stop before State mutation, staging, or commit and report Scope's exact amendments with reasons or exact analysis blocker;
- do not apply proposed document changes during the close invocation;
- preserve the existing target-sensitive operation result: `blocked-not-closed` for a normal close, `close-transaction-failed` for a resumable incomplete close, and `already-closed` for committed closure;
- Scope owns the deep evidence-first analysis; Close Gate retains State, staging, commit, and operation-result authority.

This is direct skill delegation, not literal nested `\SCOPE` command execution and not a second documentation-analysis implementation inside Close Gate.

## Validation strategy

1. Static review proving direct Scope-skill delegation, one transaction owner, and no literal command recursion.
2. Route traces for:
   - Scope returns no document action and closure continues;
   - Scope proposes an update, creation, or link amendment and closure stops before State mutation;
   - Scope reports a maintained-document contradiction and closure routes back to the owning lane;
   - unrelated dirty Markdown remains outside the close decision and commit set.
3. Whole-document review of `close_gate.md`, Scope authority, Planner routing, and lifecycle ownership after implementation.

## Close readiness

Close-ready. The Scope delegation is expressed once as a thin mechanical stop/continue corridor, the distinct reporting obligation remains in Required Output, and the complete resulting Close Gate is review-clean.

### STEP-01 — Settle the close-time documentation reconciliation contract

Stage: final_review
State: completed
Depends on: none

#### Subject

Determine whether every explicit plan/task closure must include a bounded audit of maintained documentation affected by the accepted lane result. The decision must distinguish a required documentation-integrity prerequisite from an unbounded repo-wide review, and must define what happens when the audit finds missing updates, missing links, stale competing authority, or a possible new document.

#### Implementation

Selected mechanism: direct delegation from Close Gate to `openai/skills/scope/SKILL.md`.

- Scope receives the exact plan-or-task target, complete accepted lane result, and an explicit exclusion for the target and linked planner close-set.
- Scope performs the deep actor/artifact mapping, evidence gathering, analysis, and validation.
- Close Gate continues only on `no document action required`.
- Any required update, creation, or link amendment stops before State mutation, staging, or commit and preserves the existing normal/resumable/already-closed operation result.
- The result proposes exact amendments and reasons but does not apply them during closure.
- Close Gate retains transaction ownership; Scope does not gain close, mutation, staging, or commit authority.

#### Status info

- Implemented in `openai/skills/planner/close_gate.md`; `openai/skills/planner/SKILL.md` remains unchanged as the thin router.
- The final Scope corridor appears once, after complete accepted lane-result derivation and before any close-set mutation.
- Scope owns semantic document analysis. Close Gate retains only invocation timing, pre-mutation stop/continue behavior, exact reporting, and target-sensitive operation results.
- The target and linked planner close-set are excluded from additional-document findings, preventing self-blocking closure.
- Scope may formulate exact amendments with reasons; Close Gate does not apply those document changes during the close invocation.
- Duplicate Scope mechanics were removed from the Governing Contract, Non-Actions, and Failure guard. The Required Output line remains because it carries distinct reporting information.
- Whole-document review passed: fresh-chat clarity, LLM-first mechanical expression, balanced Markdown fences, procedure numbering `1` through `32`, skip references, commit corridor, and dependency-release corridor are intact.
- Complete scoped diff review passed without truncation. Markdown-only validation; no Python or runtime tests apply.
- Agile progression result: `AGILE + PASS + objective_satisfied`; no additional work unit is required.

## Closure evidence

- Closure reason: the Scope-backed documentation reconciliation prerequisite is implemented as one thin LLM-first stop/continue corridor and passed final whole-document review.
- Remaining-work outcome: no plan steps, blockers, validation gaps, or follow-up work remain inside this lane.
- Primary closure commit-set: `openai/skills/planner/close_gate.md` plus this closed plan state.
- Dependency reconciliation result: no live `Depends on` edges; no container mutation was required.
- Documentation reconciliation result: no additional maintained document must be updated, created, or linked; `openai/wiki/prompt_library.md` remains an accurate compact route summary and `openai/concepts/planner_work_unit_lifecycle__sot.md` remains consistent as the lifecycle owner.
- Validation result: complete artifact reread, balanced Markdown fences, Close Procedure numbering `1` through `32`, skip references, commit corridor, dependency-release corridor, and complete scoped diff review all passed; no runtime tests apply to this Markdown-only lane.
