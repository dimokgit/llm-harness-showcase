---
pip_type: STANDARD
pip_scope: per_task
pip_priority: governing
llf_profile: executable_complex
standard_id: positive_rule_bias__sot
version: v0.6
last_pip_update: 2026-08-05
artifact_role: rule_polarity_governor
status: active
title: Positive Rule Bias
---

# Positive Rule Bias — SoT

## Purpose
Bias LLM-first specs toward **positive execution rules** and treat **negative-form rules** as suspect by default.

This SoT exists to reduce execution entropy, lower DBR, and improve determinism by pushing specs to say **what runs**, **in what order**, and **what state/result must hold**, instead of surrounding weak corridors with defensive prohibitions.

## Core thesis
Positive rules are preferred.

A negative-form rule is not automatically wrong, but it is presumed to be a **compensation** until proven load-bearing.

A **cluster of negative-form rules** is a possible sign that the document’s **positive execution order is under-specified**.

In control-plane or stateful docs, the same cluster may indicate that an **explicit positive state machine** is missing or under-specified.

The job is to inspect the surrounding corridor and determine whether the negative can be removed by making the positive execution order more explicit and more deterministic.

## Applicability
Use this SoT when reviewing or drafting:
- governors
- runbooks
- command specs
- evaluators
- validators
- protocol docs
- baseline/state continuity docs
- other LLM-first documents where rushed reading is expected

Use it as a **bias + audit discipline** that preserves residual load-bearing negatives.

## Binding definitions
- **positive rule** = a rule that states what runs, what holds, what is emitted, or what order governs execution
- **negative-form rule** = a rule framed as `do not`, `must not`, `never`, `cannot`, or equivalent prohibition language
- **positive execution order** = the smallest explicit ordered corridor that lets a capable LLM execute the document correctly without relying on exclusions or guesswork
- **explicit positive state machine** = a positively stated set of states, transitions, gates, and terminal outcomes that lets a capable LLM determine what happens next without relying on prohibitions, fallback guesswork, or scattered exclusions
- **compensation negative** = a negative-form rule that exists mainly because the positive execution order, scope boundary, precedence, or state contract is under-specified
- **load-bearing negative** = a negative-form rule whose removal would create a realistic harmful alternate execution path that still looks locally compliant
- **negative cluster** = 2 or more negative-form rules concentrated in one section, corridor, or control-plane block
- **harmful alternate execution path** = a wrong but plausible path that changes behavior, output, precedence, selected target, state mutation, or STOP handling
- **local compliance illusion** = a result that looks compliant inside one paragraph or section but is wrong at the document level
- **polarity audit** = the keep / rewrite / delete evaluation required by this SoT

## Default bias (binding)
1. Prefer positive rules.
2. Treat each negative-form rule as a possible compensation.
3. Treat negative clusters as a possible sign that positive execution order is under-specified.
4. In control-plane or stateful docs, also test whether an explicit positive state machine is missing or under-specified.
5. When a negative rule appears, inspect the surrounding corridor before deciding its fate.
6. Prefer strengthening positive execution order over adding or preserving defensive prohibitions.
7. Keep a negative-form rule only when it is clearly load-bearing and replacing it with a stronger positive corridor rule would reduce determinism.

## Rule polarity test (binding)
For each negative-form rule, ask these questions in order:

1. **What harmful path is this blocking?**
   - If none can be named, the rule is presumptively non-load-bearing.

2. **Is the blocked path only possible because order, scope, precedence, or state flow is under-specified elsewhere?**
   - If yes, prefer fixing that positive corridor.

3. **If the corridor were made explicit, would the negative still be needed?**
   - If no, rewrite or delete the negative.

4. **Would removing the negative create a realistic harmful alternate execution path that still looks locally compliant to a capable LLM?**
   - If no, delete it.
   - If yes, continue.

5. **Can the same protection be expressed as a positive invariant, precedence rule, ordered step, or state/result requirement?**
   - If yes, rewrite positively.
   - If no, keep the negative and justify why it is load-bearing.

## Negative-cluster diagnostic (binding)
When 2 or more negative-form rules appear in the same section or control corridor, run this diagnostic before assigning individual rule fates:

1. Identify the corridor or state transition those negatives are trying to protect.
2. State the corridor in positive form as an ordered sequence. In control-plane or stateful docs, state the relevant explicit positive state machine or transition ladder.
3. Re-test each negative against the now-explicit corridor.
4. Remove any negative that became redundant.
5. Rewrite any remaining scope/order negative as a positive precedence or ordering rule.
6. Keep only residual load-bearing negatives.

Interpretation rule:
- a negative cluster is evidence of a possible structural weakness, not proof
- the weakness is often one of these:
  - missing execution order
  - missing or under-specified explicit positive state machine
  - weak scope boundaries
  - hidden precedence
  - under-specified state continuity
  - mixed-purpose section boundaries

## Anti-churn guardrail (binding)
- Emit a patch only when corridor analysis identifies a concrete harmful alternate execution path or a net-reduction cleanup that improves determinism.
- If the execution corridor or explicit positive state machine is already sufficient for correct execution by a capable LLM, prefer leaving the document unchanged.
- Add net new obligations only when the audit names a concrete harmful alternate execution path that remains plausible after corridor analysis.
- If no such path exists, the pass may only:
  - delete duplicates
  - delete reminder-style wrappers
  - perform net-reduction cleanup
  - leave the document unchanged
- Judge edits by process entropy and determinism; verbosity is secondary.
- Surface missing precedence or state rules as corridor repairs.

## Classification outcomes (binding)
Every audited negative-form rule must end in exactly one of these states:

### Delete
Use when:
- the rule blocks no realistic harmful path
- the positive corridor already makes the bad path unreachable
- the rule is a duplicate, reminder, or warning-style wrapper

### Rewrite positively
Use when:
- the rule is really about order, scope, precedence, preservation, required equality, or required output
- the same protection can be carried by a positive invariant or corridor statement

Preferred rewrite targets:
- ordered execution step
- precedence statement
- state-preservation rule
- equality/consistency rule
- required output/result statement
- validity requirement

### Keep as negative
Use only when all of the following hold:
- a realistic harmful alternate execution path exists
- the path would still look locally compliant to a capable LLM
- stronger positive wording would lose determinism
- the kept negative has a short explicit justification

## Strong preference against literal negatives
Literal `do not` / `must not` / `never` rules should be rare.

A document is stronger when it says:
- what runs
- what takes precedence
- what state is preserved
- what output/result must match
- what validity conditions must hold
- where execution stops

rather than repeatedly saying what not to do.

## Hard exceptions
The following may justify residual negative-form language when positive restatement would materially weaken determinism:
- hard safety boundaries
- explicit refusal boundaries
- impossible/unsupported action bans
- irreversible corruption bans
- legal/compliance prohibitions when the prohibition itself is the operative rule

Even here, test whether the surrounding corridor can carry most of the protection positively and leave only the irreducible prohibition.

## Polarity audit protocol (required)
0. **SoT list:** print exact `/mnt/data/...` paths used.

1. **Map the corridor first.**
   - identify execution order
   - identify control-plane sections
   - identify state transitions
   - identify STOP or exit points

2. **Inventory negative-form rules.**
   - collect literal `do not`, `must not`, `never`, `cannot`, and equivalent prohibition clauses
   - include duplicated STOP fallout if it appears in multiple locations

3. **Cluster by section/corridor.**
   - find local concentrations
   - identify which corridor or state transition each cluster appears to protect

4. **Run the rule polarity test for each item.**

5. **Propose corridor repairs first.**
   - if a cluster suggests under-specified positive execution order, strengthen the corridor before deciding final rule fates

6. **Assign final outcome to each negative rule.**
   - delete
   - rewrite positively
   - keep as negative with explicit justification

7. **Emit a patch decision.**
   - prefer the smallest edit set that reduces entropy and increases determinism
   - `# (no changes suggested)` is a valid outcome when the anti-churn guardrail blocks edits

## Required output schema
When this SoT is used for an audit, output sections in this order:
1. `## SoT paths used`
2. `# Polarity audit`
3. `# Negative-rule inventory`
4. `# Cluster diagnosis`
5. `# Keep / rewrite / delete table`
6. `# Positive corridor repairs`
7. `# Residual justified negatives`
8. `# Suggested patch`

## Formatting rules
- `Negative-rule inventory` may be a list or table, but must cover every negative-form rule found in scope
- `Cluster diagnosis` must explicitly call out whether a cluster suggests under-specified positive execution order
- `Keep / rewrite / delete table` must include columns:
  - `rule | section | harmful path blocked | verdict | positive replacement or justification`
- `Residual justified negatives` must be empty if no kept negatives remain
- `Suggested patch` must be a plain fenced `diff` block only
- the `Suggested patch` block may contain `# (no changes suggested)` when no edit clears the anti-churn guardrail



## Heuristic cues
Signs a negative is probably a compensation:
- it says a later rule must not decide something that an earlier section should already have fixed
- it repeats STOP fallout already implied elsewhere
- it bans an output shape already made impossible by the explicit output contract
- it preserves state only because state continuity was never positively stated
- it warns against misuse of a step instead of fixing the corridor order of that step

Signs a negative may be load-bearing:
- the prohibited path remains plausible even after the positive corridor is explicit
- the path causes silent corruption, unsafe output, or false compliance
- the prohibition itself is the operative contract, not just a wrapper around a missing corridor

## Tiny transformation patterns
Prefer these transformations when they preserve behavior:

- `do not use X to decide Y`
  -> `Y is decided in §A; X runs only after Y is fixed`

- `do not change STATE.foo`
  -> `preserve STATE.foo`

- `must not output Q unless ...`
  -> `the emitted Q matches the validated/updated source of truth`

- `never emit unversioned artifact names` 
  -> `artifact names use exactly this versioned pattern: ...`

- `do not continue when validity fails`
  -> `if validity fails, STOP and keep state unchanged`

## Canonical doctrine sentence
Use this sentence verbatim when needed:

> Treat clusters of negative-form rules as a possible sign that positive execution order is under-specified.

## STOP language
Use this exact pattern when polarity audit input is missing or ambiguous:

> **STOP: request X; resume the audit only after X is supplied.**
