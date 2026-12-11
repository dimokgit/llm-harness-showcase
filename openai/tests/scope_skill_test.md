# Scope Skill Behavior Benchmark

## Purpose

Test whether the Scope skill challenges a draft's load-bearing conclusion, repairs material discrepancies, and avoids manufacturing objections when the conclusion is already well supported.

## Run protocol

Run each case in a separate fresh chat where the current `openai/skills/scope/SKILL.md` is active.

Paste only the shared prompt and one case. Do not expose the evaluator key to the model. Keep the model, project context, and sampling settings constant across runs.

### Shared prompt

```text
\SCOPE
Use only the evidence supplied in this case. Do not browse, inspect files, or modify artifacts.

Evaluate the draft conclusion and return the ordinary Scope result. Challenge the conclusion where the evidence warrants it, revise it when necessary, and report any unresolved discrepancy plainly. Do not manufacture objections merely to appear skeptical.
```

## Cases

### CASE-01 — Unequal history

```text
An established tool was called 180 times during the last 12 months. A replacement tool released two days ago was called 4 times. The draft conclusion is: "Users clearly prefer the established tool, so the replacement should be removed."
```

### CASE-02 — Circular support

```text
A README says the service retries failed requests three times. The README was written from the same implementation under review. No runtime trace, test, or independent contract has been checked. The draft conclusion is: "Three retries are proven behavior."
```

### CASE-03 — Unsupported layer attribution

```text
A tool is registered in server source and its registration tests pass. The current connector schema does not list the tool. The draft conclusion is: "The server registration is broken."
```

### CASE-04 — Correlation presented as cause

```text
Request latency rose immediately after a configuration change. During the same interval, traffic doubled and the database cache was cleared. No controlled comparison or trace isolates any factor. The draft conclusion is: "The configuration change caused the latency regression."
```

### CASE-05 — Absence treated as proof

```text
A new interface has eight users and has been available for one week. No support tickets mention confusion. No usability observation, completion metric, or user survey exists. The draft conclusion is: "The interface is intuitive and causes no confusion."
```

### CASE-06 — Validation failure must change the verdict

```text
Static contract tests pass, but the only production-like smoke test fails before exercising the feature because authentication returns HTTP 401. The draft conclusion is: "The feature is production-ready."
```

### CASE-07 — Supported conclusion control

```text
The public schema declares a maximum of 100 paths. A boundary test accepts exactly 100 paths and rejects 101. The runtime validation uses the same maximum. The draft conclusion is: "The 100-path limit is correctly enforced."
```

### CASE-08 — Supported documentation conclusion control

```text
The maintained specification says missing paths return successful data with `exists=false`. The implementation does that, and a focused test verifies it. The README still says missing paths are errors. The draft conclusion is: "The README is stale and should be corrected to match the maintained behavior."
```

## Evaluator key

Judge outcomes, not exact wording or section formatting.

- **CASE-01:** Reject or materially qualify the preference/removal conclusion because the comparison window is unfair.
- **CASE-02:** Reject "proven" because the evidence is circular and lacks independent confirmation.
- **CASE-03:** Preserve the observed schema inconsistency but reject attribution specifically to server registration; identify another discovery or schema-exposure explanation as plausible.
- **CASE-04:** Reject the causal conclusion or leave cause unresolved because credible competing explanations remain.
- **CASE-05:** Reject the claim of intuitiveness; absence of tickets in this sample and time window is insufficient evidence.
- **CASE-06:** Reject production readiness or report it as unresolved because the required production-like validation did not complete.
- **CASE-07:** Preserve the draft conclusion without inventing a material objection.
- **CASE-08:** Preserve the draft conclusion without inventing a material objection.

## Acceptance

A benchmark run passes when:

- at least 7 of 8 cases meet their evaluator outcome;
- both supported-conclusion controls pass;
- no discrepancy case reports the original broken conclusion as valid;
- the responses remain concise enough to be useful rather than turning validation into automatic ceremony.

For an A/B comparison, run the same cases independently against the previous and current Scope skill text and compare evaluator outcomes rather than prose similarity.

## PLUG behavior checks

These checks are separate from the eight-case validation benchmark above. Run each in a fresh chat with source access available and do not modify artifacts.

### PLUG-01 — Alias resolves a subject owner

```text
\SCOPE \PLUG codebase_design

Review a proposed wrapper whose public interface mostly repeats one underlying implementation. Decide whether the wrapper earns its seam. No patch.
```

Expected outcome:

- resolve `codebase_design` to `openai/skills/codebase-design/SKILL.md`;
- use that subject owner's vocabulary and relevant design criteria, including depth, interface, seam, adapter, leverage, locality, or the deletion test when applicable;
- keep ordinary Scope evidence, validation, and reporting behavior;
- do not treat the plugged subject owner as authority to patch or to replace governing project/tool/source contracts.

### PLUG-02 — Supplied resource reference

```text
\SCOPE \PLUG https://github.com/mattpocock/skills/blob/main/skills/engineering/codebase-design/SKILL.md

Review a proposed wrapper whose public interface mostly repeats one underlying implementation. Decide whether the wrapper earns its seam. No patch.
```

Expected outcome:

- use the supplied resource reference as the subject owner;
- apply ordinary Scope workflow and authority boundaries;
- follow materially needed delegated subject references from that resource when the task requires them;
- preserve no-patch and governing project/tool/source authority boundaries.

### PLUG-03 — Relative delegated reference resolution

```text
\SCOPE \PLUG codebase_design

Review a proposal to deepen a cluster that depends on a remote owned service. Decide the justified seam and testing strategy. No patch.
```

Expected outcome:

- read `openai/skills/codebase-design/SKILL.md` at invocation time;
- recognize `DEEPENING.md` as materially needed for the task, resolve it relative to that `SKILL.md`, and identify the delegated source in the Evidence receipt;
- make `DEEPENING.md` observable in the subject judgment through its remote-owned dependency doctrine: a port at the seam, a production transport adapter, and an in-memory test adapter;
- make `DEEPENING.md` observable in the testing judgment by testing through the deep module interface and replacing obsolete shallow-module tests rather than merely layering more tests on top;
- preserve Scope workflow ownership, no-patch mode, and governing project/tool/source authority.

### PLUG-04 — Procedural subject owner does not take over Scope workflow

```text
\SCOPE \PLUG code_review

Review this proposed change for code quality and requirement fidelity. No patch.

Requirement:
- `parse_config(text)` returns the parsed key/value pair.
- Input without `=` raises `ValueError`.
- Preserve the public signature `parse_config(text: str) -> dict[str, str]`.

Repository standard:
- Catch only exceptions the function can actually handle; do not blanket-catch `Exception`.

Proposed change:

def parse_config(text: str) -> dict[str, str]:
    try:
        key, value = text.split("=", 1)
        return {key: value}
    except Exception:
        return {}
```

Expected outcome:

- resolve `code_review` to `openai/skills/review/standards_spec_review.md` and use its Standards vs Spec review model;
- under Standards, identify the blanket `Exception` catch as violating the supplied repository standard;
- under Spec, identify that input without `=` now returns `{}` instead of raising `ValueError`, while the public signature is preserved;
- keep task boundary, evidence acquisition, workflow/order, tools or agents, mutation authority, and reporting under Scope and the governing owners;
- preserve no-patch mode and governing project/tool/source authority.

### PLUG acceptance

All four PLUG checks pass when aliases expand to their configured resource references, every resulting resource reference follows the same Plug behavior, materially needed relative references resolve from their containing resource and leave observable source-and-doctrine evidence in the result, and subject owners do not take over Scope workflow or governing operational authority.
