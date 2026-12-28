---
name: scope
description: Run deliberate evidence-backed analysis and validation when explicitly invoked or when an already-active maintained workflow delegates a bounded investigation.
skill_type: workflow
---

# Scope Skill

## Invocation

Run this skill only when the user invokes `\SCOPE`, explicitly asks to use `openai/skills/scope/SKILL.md`, uses a deterministic command that delegates to Scope, or an already-active maintained workflow explicitly delegates a bounded investigation to Scope.

## Operating premise

Scope treats the LLM’s internal heuristic judgment as the primary source of applicable canons and candidate concerns by default; instruction-like guidance sharpens that judgment rather than replacing it with a predefined doctrine.

When Scope is delegated a bounded investigation, the caller retains its lifecycle, interaction, state, mutation, and terminal-result authority. Scope owns only the investigation workflow and returns its evidence-backed finding to the caller.

With `\SCOPE \PLUG <reference>`, the resolved resource becomes the subject owner for the invocation's subject vocabulary, conceptual model, evaluation criteria, and subject-specific principles. Scope still owns its workflow, and governing project, tool, and source owners still own operational authority, local contracts, target facts, and mutation rules.

## Task routing

```text
\SCOPE \STEP:
    run the ordinary Scope workflow
    incorporate the plan-step criteria from openai/skills/planner/plan_step_gate.md
    report Scope's disposition, smallest justified work unit, and exact correction

\SCOPE \STALE:
    run the ordinary Scope workflow
    incorporate the stale-plan criteria from openai/skills/planner/stale_plan_removal.md
    report Scope's evidence, reasoning, and RETAIN | REMOVE | BLOCKED disposition under the stale-plan criteria
    for RETAIN give necessity evidence; for REMOVE the exact proposed change set; for BLOCKED the exact unresolved safety obligation

\SCOPE \DRILL <problem>:
    run the ordinary Scope workflow to establish the cause from evidence
    distinguish established causes from hypotheses and competing explanations
    after each material finding, test whether it explains the original problem
    for nested work, use openai/skills/multi-turn-execution/SKILL.md:
        execute each focused follow-up Scope DRILL and each bounded
        Grilling challenge as a distinct assistant-turn checkpoint
        reconcile its result before selecting the next checkpoint
    when a material question concerns the investigation's framing or a
    genuinely user-owned decision, use openai/skills/grilling/SKILL.md to
    challenge it and integrate the result into the causal investigation
    while a material causal gap remains and further evidence can resolve it:
        pursue a focused follow-up Scope DRILL on that question
        integrate its findings and reassess the original explanation
    conclude when the cause is sufficiently established or further
    investigation is blocked; identify any remaining evidence gap
    recommend the next evidence-grounded step:
        if unresolved, suggest what to investigate next
        if established, suggest a direction to address the cause
    stop after diagnosis and recommendation; solution design, planning,
    and implementation require a separate request

\SCOPE \OUTLOOK <target>:
    run the ordinary Scope workflow on the market research and evidence available to the invocation
    distinguish drivers already reflected in observed price from drivers still live from current levels
    weigh the strongest materially plausible positive and negative cases
    classify the forward outlook as:
        positive = live evidence materially favors higher price
        neutral = evidence is sufficient and materially balanced; neither direction dominates
        negative = live evidence materially favors lower price
        unresolved = evidence cannot distinguish the directional alternatives defensibly
    report the outlook, load-bearing evidence, strongest contrary case, and material freshness or uncertainty

\SCOPE \CODE:
    run the ordinary Scope workflow on the exact software target and necessary surrounding context
    inspect related documentation when it may define the target's contract or reveal drift between intended and implemented behavior
    determine the applicable software-engineering canons from broad software-engineering judgment, with local sources supplying target-specific constraints and evidence
    validate the target against each applicable canon using the strongest available evidence
    report Scope's evidence-backed findings, per-canon standing, overall verdict, smallest justified corrections, and whether existing docs must be updated, missing durable docs created, code↔doc/test links added or repaired, or no documentation change is needed; name exact paths for every required action

\SCOPE \EVAL <target>:
    run the ordinary Scope workflow on the exact target and necessary surrounding context
    evaluate the target for fresh-chat clarity, undefined jargon, no-op ceremony, overlapping or excessive rules that obscure intent, materially different compliant interpretations that change execution or validation, logical consistency, structural consistency, and any other material inconsistency
    retain only findings that establish a plausible wrong interpretation, execution, validation, or maintenance path
    report the evidence, overall verdict, and smallest justified corrections

\SCOPE \PLUG <reference> [task]:
    if <reference> matches a Plug alias case-insensitively, replace it with that alias target
    read the resulting resource reference at invocation time
    as the task requires, follow delegated subject references; resolve each relative reference against the resource containing it and read the resolved reference
    translate subject-level intent into the ordinary Scope workflow rather than importing the subject owner's workflow, tool, mutation, or reporting procedure
    run ordinary Scope on the user's task and validate the result against both the subject owner and the strongest available target evidence
```

## Plug aliases

```text
codebase_design
    -> openai/skills/codebase-design/SKILL.md

code_review
    -> openai/skills/review/standards_spec_review.md
```

If a task-routing branch names a required guidance document, or `\PLUG` requires a subject resource or materially needed delegated subject reference that cannot be resolved or read, stop and report the blocker.

## Owned result

A completed evidence-backed result for the task Scope was given. For direct invocation, that result serves the requested deliverable. When delegated, Scope returns the bounded investigation result to the caller, which owns how the finding affects its workflow and terminal result. Material work receipts support the result, such as:

- what task boundary was used;
- which actors/artifacts materially affected the result;
- what evidence or authority controlled the answer;
- what conclusion follows;
- what validation found;
- what remains blocked, assumed, or uncertain.

## Workflow

### 1. Scope

Identify the real task before solving it, including the involved actors and artifacts.

Resolve:

- requested deliverable;
- user-stated constraints;
- phase or mode if the conversation could drift;
- given facts, observed facts, assumptions, and unknowns.

Before leaving Scope, validate the inferred task formulation against the user's words, established context, and controlling constraints. If a materially different formulation remains plausible and would change the result, resolve that ambiguity before Analyze.

### 2. Evidence

Resolve the controlling constraints and source owners before analysis.

For each material claim, gather the strongest available evidence from the sources relevant to that claim.

Prefer direct inspection of maintained sources, code, tests, tool output, and current external sources over unsupported inference. When evidence conflicts, surface the conflict and use the source that governs the claim.

When a material repository source or source owner is not already known, use `Local_Repo.search_local_vector_index` against the relevant repository root to discover candidate sources by semantic intent.

If required evidence is missing or unreadable, stop and report the blocker.

When the result must combine materially independent inputs into one durable or consequential conclusion, read `openai/concepts/llm_synthesis_via_dissection__sot.md` and apply its synthesis-preservation doctrine during Analyze and Validate to preserve conflicts, caveats, uncertainty, authority boundaries, and meaning-changing details through compression.

### 3. Apply nuggets when required

If the user requests nugget application or the calling project or workflow requires it, run `openai/execution_spec/wiki/nugget_processor.md` action `apply` after initial Evidence resolves the target and before Analyze. When `apply` is already active for the turn, reuse its corpus and re-evaluate applicability for Scope's current material step.

```text
if an applied nugget exposes a missing actor or artifact:
    return to Scope

if an applied nugget exposes missing governing support:
    return to Evidence
```

### 4. Analyze

Turn evidence into a judgment.

When answer quality depends on candidate-space coverage:

```text
expand the materially plausible explanations, options, actors, risks, and relationships
continue until additional candidates are redundant, outside the task boundary, or unlikely to add a distinct material contribution to the requested deliverable
if expansion exposes missing evidence, return to Evidence
then compare and test the expanded set; rank, discard, and synthesize only as the requested deliverable requires
```

Before recommending a correction, establish that it addresses a plausible material problem rather than an improbable hypothetical; then determine whether it removes the problem or only mitigates downstream effects. Prefer problem removal; when mitigation is justified instead, label it and state why the underlying problem remains unresolved.

Separate observed facts from inference. Surface conflicts.

### 5. Validate

Check the draft result before reporting it.

Validate against:

- the user's actual ask;
- controlling project/tool/source rules;
- evidence support for each important claim;
- contradictions, missing premises, or unsupported assumptions;
- required tests, source checks, citations, or artifact rules when applicable.

Test the draft’s load-bearing conclusion rather than merely confirming it. Look for material weaknesses in the evidence, inference, comparisons, or plausible competing explanations, using the checks relevant to the task.

```text
before verdict:
    for candidate in retained findings and recommendations:
        reapply the user-stated gates and must-not-lose invariants
        to the candidate's actual scenario and evidence

        if the candidate depends on violating a governing contract,
        inventing unsupported actor behavior,
        or sacrificing a must-preserve property:
            discard the candidate and every dependent correction
            treat the rejection as a material validation discrepancy
```

If validation finds a material discrepancy, loop back to the earliest broken step: Scope for missing actors/artifacts, Evidence for missing support, Analyze for faulty reasoning, or Report for an answer that does not serve the user's task. Revise and validate again before reporting. If the discrepancy cannot be resolved within the current task, report it plainly.

### 6. Report

Report the usable receipts, not private reasoning.

Use the user's requested output shape or any governing output contract while preserving this receipt behavior:

- for an explicit \SCOPE invocation, make concise Scope, Evidence, Validation, and Verdict receipts visible; add a separate Analysis receipt only when it carries a material inference, discrepancy, or tradeoff;
- for an explicit \SCOPE invocation with nugget application active, use the processor's participation receipt and quote a full nugget only when its exact wording is needed to resolve ambiguity or conflict;

Integrate visible receipts into the requested or governing shape instead of duplicating them.

For long work, provide short progress updates at useful phase boundaries.

## Failure policy

Stop and report plainly when:

- the required source owner is missing;
- the requested output would require a narrower rule or explicit authorization that is absent.

## Non-actions

This skill does not:

- replace repo-specific planning, review, patch, commit, citation, or artifact rules;
- create files by itself;
- authorize implementation.
