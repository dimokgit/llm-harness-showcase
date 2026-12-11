---
artifact_role: planner_agile_plan_mode_gate
owner_skill: openai/skills/planner/SKILL.md
status: active
source_reference: openai/concepts/planner_work_unit_lifecycle__sot.md
---

# Planner Agile Plan Mode Gate

## Purpose

Select the plan-creation mode and, when Agile Plan Mode applies, create or extend the plan without inventing later work units whose need depends on unresolved evidence.

This gate is the detailed agile-plan creation and progression procedure for `openai/skills/planner/SKILL.md`. The main `SKILL.md` remains the Planner entrypoint and mode router.

## Authority boundary

`openai/concepts/planner_work_unit_lifecycle__sot.md` owns:

- plan, task, and step meaning and structure;
- progressive decomposition;
- Stage and State semantics;
- dependencies and waiting;
- task materialization;
- current-focus selection;
- completion and closure meaning.

`openai/skills/planner/plan_step_gate.md` owns the evidence-based admissibility disposition for every proposed initial or later agile plan step.

This gate owns only:

- `AGILE | PREDEFINED | unresolved` plan-mode classification plus a separate `PASS | BLOCKED` gate result during plan creation;
- the canonical embedded Agile recovery contract for new plans and the routing-purpose conformance check for existing plans;
- the required checklist-form `## Roadmap` section for new Agile plans;
- derivation of one proposed current or next plan-level work unit for an agile plan;
- bounded persistence of that work unit after Plan Step Gate admissibility and lifecycle-owned heading-topology conformance are established;
- the decision to add no next work unit when the objective is already satisfied.

Planner owns activation, artifact and mutation authorization, the checks in `SKILL.md`'s `## Mutation invariants`, the universal receipt, and return handling. Existing Planner gates retain their current ownership.

## Use when

Use this gate when:

- Planner is creating a new plan;
- an existing plan's `## Planning mode` declares `Agile.` and no nonterminal plan-level work unit remains, so the gate can verify the recovery contract and determine whether another work unit is required.

Ordinary status maintenance inside the current agile work unit does not invoke this gate.

## Required inputs

For new-plan classification:

- final objective;
- settled semantics, boundaries, compatibility requirements, safety constraints, and non-goals;
- current evidence about the implementation path, required work units, and dependencies;
- explicit user plan-mode preference when present;
- intended plan path when a durable artifact will be created.

For existing-agile-plan progression:

- complete current plan;
- the most recent terminal plan-level work unit and its lifecycle evidence;
- current objective and settled invariants;
- current repository or subject evidence needed to determine whether another unit is required.

## Mode classification

Apply this corridor in order:

```text
if the final objective or governing invariants are too unclear
for any plan to be created without inventing subject doctrine:
    plan_mode = unresolved
    gate_result = BLOCKED

else if the user explicitly requests Agile Plan Mode:
    plan_mode = AGILE
    gate_result = PASS

else if the user explicitly requests a predefined plan:
    if every material work unit and dependency is already supported by evidence:
        plan_mode = PREDEFINED
        gate_result = PASS
    else:
        plan_mode = unresolved
        recommended_mode = AGILE
        gate_result = BLOCKED

else if the necessity, shape, or ordering of later work units
materially depends on evidence that has not yet been produced:
    plan_mode = AGILE
    gate_result = PASS

else if the material work units and their ordering are already supported
as independently necessary:
    plan_mode = PREDEFINED
    gate_result = PASS

else:
    plan_mode = AGILE
    gate_result = PASS
```

Return `gate_result = BLOCKED` only when proceeding would require inventing the objective, settled invariants, or evidence claimed to justify the requested plan shape. `BLOCKED` is never a plan mode.

## Classification evidence

A future unit is evidence-dependent when its necessity, boundary, mechanism, owner, or ordering could materially change after the current unit completes.

A predefined unit is supported only when available evidence already establishes that:

- the unit is independently necessary;
- its subject is recoverable;
- its dependency position is real rather than guessed;
- completing an earlier unit cannot make it disappear or materially redefine it.

Plan length alone does not select the mode.

## Canonical embedded Agile recovery contract

Every new agile plan copies the text inside this fence verbatim as a plan-level section:

```text
## Planning mode

Agile.

Recovery contract:

- Maintain the current plan-level work unit using `openai/skills/planner/SKILL.md` executable lifecycle checks and the selected gate; the lifecycle SoT remains the canonical doctrine owner.
- Keep at most one nonterminal plan-level work unit.
- Run the current work unit using XP project-management and coding practices; for code changes, use TDD to drive the smallest real working slice, then let its observed behavior expose the next problem worth solving.
- After that unit reaches `State: completed | cancelled`, route through `openai/skills/planner/agile_plan_mode.md`.
- Then either finish because the objective is satisfied or add exactly one next plan-level work unit derived from current evidence.
- Later plan-level work units remain absent until that gate derives one from current evidence.
```

This embedded section is the durable local recovery corridor when chat context or other guidance is skipped. It records the Agile execution posture and routing only; it is not container lifecycle metadata and does not define Stage, State, dependency, selection, completion, or closure meaning. Existing plans with the older “maintain through the lifecycle SoT” recovery line remain valid: it identifies doctrinal authority, not a requirement to read the entire SoT for each work-unit mutation.

For an existing plan, read the complete live recovery contract and require it to preserve this gate's routing purpose: terminal work returns here, and later work remains evidence-derived. Missing or conflicting routing returns `BLOCKED`.

Before applying Plan Step Gate or persisting a proposed work unit, require the complete live plan and the complete proposed post-insertion plan to satisfy the lifecycle-owned heading topology. For creation, require the complete candidate plan to conform. Otherwise return `BLOCKED` before Plan Step Gate or work-unit persistence.

## New agile plan procedure

When classification returns `AGILE`:

1. Use Planner's executable lifecycle checks to prepare the complete plan container without writing. For the exact initial `## Close readiness` information classes, consult only the SoT's `## Plan close sections` by heading; block if that section is unavailable.
2. Preserve the final objective and every settled invariant needed to prevent later rediscovery or destination deletion.
3. Include the canonical embedded Agile recovery contract verbatim.
4. Include exactly one plan-level `## Roadmap` section containing one or more Markdown checklist items.
5. Derive one proposed nonterminal plan step for the earliest genuinely unresolved work.
6. Start the proposed step at the earliest valid Stage supported by inherited decisions and evidence.
7. State one coherent result that completing the proposed step must achieve, so it can determine whether another work unit is needed.
8. Apply `openai/skills/planner/plan_step_gate.md` to the unpersisted proposed step.
9. If the disposition is not `RETAIN`, return `BLOCKED` with the disposition and exact correction; create no plan artifact. A corrected unpersisted candidate may be evaluated again.
10. On `RETAIN`, create the plan with exactly that one nonterminal step and leave future work units absent.
11. Apply the post-mutation checks and any matching hook under `SKILL.md`'s `## Mutation invariants`; return the reconciled state result.

## Existing agile plan progression

When an agile plan may need another work unit:

1. Read the complete live plan, require its heading topology to conform, and verify that its recovery contract preserves this gate's routing purpose.
2. Resolve all contained steps under Planner's executable lifecycle checks.
3. If any current nonterminal plan-level work unit remains, keep it and add nothing.
4. Evaluate the most recent terminal plan-level work unit under Planner's completion checks: use completion evidence for `completed`; use the recorded cancellation partial-work outcome for `cancelled`.
5. Re-evaluate the final objective against that terminal-outcome evidence and current repository or subject state.
6. If the final objective was achieved, add nothing and return `objective_satisfied`.
7. Otherwise, return `objective_superseded` and add nothing **only** when an explicit user-authorized supersession or transfer is independently supported; the superseded work has an exact verified current successor owner; every contained step is terminal with honest cancellation/partial-result evidence; and no unassigned work remains in this plan. Return the decision authority, successor path, transferred scope, and unimplemented-work caveat as evidence. Do not infer this outcome from a cancelled step, a target plan's own claim, or the existence of a newer plan alone. The successor's objective need not yet be completed.
8. Otherwise, if another unit is required, derive one proposed next plan step for the earliest unresolved requirement proven by current evidence.
9. Apply `openai/skills/planner/plan_step_gate.md` to the unpersisted proposed step.
10. If the disposition is not `RETAIN`, return `BLOCKED` with the disposition and exact correction; add no step. A corrected unpersisted candidate may be evaluated again.
11. On `RETAIN`, add exactly that one plan step with `State: next`.
12. Apply the post-mutation checks and any matching hook under `SKILL.md`'s `## Mutation invariants`; return the reconciled state result.

If current evidence does not support one coherent next unit, return `BLOCKED` rather than creating a vague placeholder.

This gate creates the next unit but does not select or activate it. Explicit selection-only activation remains owned by Next Gate; authorized work-entry activation follows Planner's executable lifecycle checks.

## Agile plan conformance guards

Return `BLOCKED` when:

- the existing plan's recovery contract is missing or conflicts with this gate's routing purpose;
- the complete candidate plan for creation, the existing live plan, or the complete proposed post-insertion plan does not satisfy the lifecycle-owned heading topology;
- more than one current nonterminal plan-level work unit exists;
- no most recent terminal plan-level work unit exists, or its `completed | cancelled` outcome lacks the required runtime lifecycle evidence;
- `objective_superseded` is proposed without independent user-authorized transfer evidence, verified current successor ownership, terminal-step partial-work records, or full allocation of unfinished in-lane work;
- the proposed next unit merely follows an earlier imagined roadmap instead of current evidence;
- the proposed initial or next unit does not receive `RETAIN` from Plan Step Gate;
- adding the proposed unit would reopen settled semantics without a concrete contradiction;
- required lifecycle, Plan Step Gate, or subject authority is missing or conflicting.

Report the exact conflicting section, step, disposition, evidence gap, or missing authority.

## Returned result

Return to Planner:

```text
Plan mode: AGILE | PREDEFINED | unresolved
Gate result: PASS | BLOCKED
Action: create_one | return_to_planner | keep_current | add_one | objective_satisfied | objective_superseded | stop
Step disposition: RETAIN | REDUCE | REPLACE | MERGE | CANCEL | LOOP BACK | not_applicable | not_reached
Evidence: <facts supporting the classification and action>
Planner-state mutation result: applied | not_needed | blocked
Plan path: <repo-relative path or none>
Current work unit: <canonical step reference or none>
```

Result meaning:

- `AGILE + PASS + create_one + RETAIN` — the gate created the initial agile plan with one admitted nonterminal step;
- `PREDEFINED + PASS + return_to_planner + not_applicable` — Planner may derive the complete proposed predefined plan, but must apply Plan Step Gate individually to every proposed plan-level step and persist none until all candidates receive `RETAIN`;
- `AGILE + PASS + keep_current + not_applicable` — the existing current unit remains the only nonterminal plan-level work unit;
- `AGILE + PASS + add_one + RETAIN` — the gate added one admitted evidence-derived `next` step;
- `AGILE + PASS + objective_satisfied + not_applicable` — the original objective was achieved and no additional unit is needed;
- `AGILE + PASS + objective_superseded + not_applicable` — independently authorized successor transfer retires the original objective, all old-plan steps are terminal, no unassigned in-lane work remains, and no additional unit is needed; this does **not** assert completed implementation;
- `unresolved + BLOCKED + stop + not_reached` — new-plan mode selection stops on the reported evidence gap or conflict;
- `AGILE + BLOCKED + stop + not_reached` — an Agile precondition fails before Plan Step Gate or work-unit persistence; report the exact conflict or evidence gap;
- `AGILE + BLOCKED + stop + <non-RETAIN disposition>` — Plan Step Gate rejects the proposed work unit before work-unit persistence and reports its exact correction.

Planner emits the single universal receipt. This gate emits no separate Planner receipt.

## Non-actions

- Keep lifecycle doctrine in `openai/concepts/planner_work_unit_lifecycle__sot.md`.
- Keep plan-step admissibility judgment in `openai/skills/planner/plan_step_gate.md`.
- Keep dependency reconciliation in `openai/skills/planner/dependency_reconciliation.md`.
- Keep work-unit selection in `openai/skills/planner/next_gate.md`.
- Keep independent-lifecycle classification in `openai/skills/planner/spawn_gate.md`.
- Keep closure and commit behavior in their existing Planner owners.
- Preserve the current agile work unit until it reaches terminal `completed | cancelled` State or an accepted loopback.
- Create no speculative backlog, future API shape, future file list, validation command, or failure policy.
- Apply no production-code, staging, or commit action through this gate.

## Failure guard

If Planner's executable lifecycle checks, `openai/skills/planner/plan_step_gate.md`, or a required canonical `## Plan close sections` source section is missing, unreadable, or materially conflicting, stop and report the exact conflict. Do not invent lifecycle or close-section meaning.

Traceability: output *this* file name to the chat.
