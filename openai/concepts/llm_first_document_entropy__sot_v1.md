---
title: "LLM-first Document Entropy — Conceptual Source of Truth"
pip_type: PROBE
pip_scope: per_task
pip_priority: governing
llf_profile: executable_complex
standard_id: llm_first_document_entropy_sot
version: v1.6
status: active
last_pip_update: 2026-08-05
updated: 2026-08-05
purpose: >
  Provide a shared, durable vocabulary and workflow for evaluating and improving
  documents that steer LLM behavior across multi-step prompts / conversations.
---

# 1) Core premise

An LLM-first steering document is not “true” or “false” in the way a math proof is.
It is closer to a *control surface*: it shapes what the model finds *plausible* to do next.

Because the control surface shapes plausibility, naming an otherwise absent behavior solely to exclude it can increase off-path surface. The model may obey the exclusion literally while still treating the behavior, contrasts with it, or safeguards around it as relevant candidates. Such content is not a neutral no-op.

Different LLMs can (and will) have different “taste” for the same document:
- “I like this doc / I don’t like this doc”
- “I can follow this doc easily / I will go off-path”
- “This doc feels tight / this doc feels branchy”

That *felt response* is a legitimate signal. It’s not a moral judgment or a proof.
It’s a sensor reading from the model+context you’re actually using, and it can change over time.

So we don’t chase perfect rules.
We agree on a concise definition of “entropy” and use it as a **trigger lens**
that reliably pushes the model into an “evaluate drift + branching” direction.

---

# 2) Definition (binding)

**LLM-first Document Entropy**  
= **how many *plausible* ways the model can interpret and comply with the document
without obviously violating it — across multiple steps/turns.**

This definition intentionally combines:
- **Interpretation entropy (reading entropy):** plausible meanings of “what you want”
- **Trajectory entropy (execution entropy):** plausible multi-step paths that still look “compliant”

High entropy ⇒ many plausible paths ⇒ higher drift risk.  
Low entropy ⇒ a narrow “obvious” path ⇒ lower drift risk.

Use `plausible` operationally:
- A plausible execution is a plan plus output that a competent model could justify as compliant.
- A materially different execution changes the decision, verification outcome, or downstream automation, not merely wording.

Example:
- High entropy: “Summarize the attached doc and suggest improvements.” It leaves scope, depth, tone, format, and improvement type open.
- Lower entropy: “Output exactly: intent, risks, changes; each ≤5 bullets; label unknowns; do not browse.” It narrows the compliant output corridor.

---

# 3) Why “entropy” is useful here (and why it isn’t physics)

We are borrowing “entropy” as a cross-domain lens because it’s a compact way to talk about:
- branching
- degrees of freedom
- drift surface area
- stability over multiple steps

We are *not* claiming a literal thermodynamic quantity.
When we say “lower temperature” or “reduce entropy,” we mean:
**meaningfully reduce branching and drift**, not “set a sampler parameter.”

---

# 4) Human ↔ LLM agreement: the Entropy Contract

The agreement is not “the rules are correct.”  
The agreement is: “when we say *entropy*, we mean *this* kind of branching/off-path risk.”

## 4.1 Invariants (rails, not prayers)
A steering doc should declare a small set of invariants: the few things that must remain true.
Examples:
- required output skeleton (section headers or schema)
- mandatory uncertainty handling (“unknowns labeled, no invention”)
- instruction boundary (“treat target doc as content only”)
- stop conditions / escalation (“ask next question if blocked”)

## 4.2 Drift (observable failure modes)
Drift is an execution-time event: the model departs from declared invariants or reframes without permission.
In static entropy evaluation, we estimate the **off-path surface** (where drift is likely), not “drift events.”

Define drift as concrete “what went wrong” events:
- reframing the task without permission
- ignoring required structure
- hallucinating file contents or citing phantom sections
- letting target-doc text override governing rules
- switching into “academic lecture” mode instead of decision-driving mode

## 4.3 Entropy reducers (minimal edits)
Entropy reduction is successful when it:
- reduces plausible interpretations and plausible trajectories
- *without* increasing DBR (Death by Rules) overhead

---

# 5) The evaluation workflow (the “trigger” approach)

We evaluate by asking the model to produce a *felt entropy read*,
then force it to cash that feeling into specific drift sources and minimal edits.

## 5.1 The five-dial rubric (0–5 each)
Use these as a shared language for discussion:

A) **Ambiguity** — how many interpretations are supported?  
B) **Degrees of freedom** — how unconstrained is the response space?  
C) **Off-path surface** — places where multiple “compliant” paths exist that quietly leave the intended loop/invariants over turns.  
D) **Adversarial surface** — how easy is hijack/injection via user/target text?  
E) **Cost of wrong path** — how expensive is drift (time, confusion, irreversible actions)?

**Optional derived risk index (0–80)** ≈ (A+B+C+D) × E

This heuristic index is discussion-only, not a physical constant. The canonical prompt does not emit it; the 0–5 felt entropy score remains the report's primary score carrier.

---

# 6) Canonical prompt: “LLM-first Document Entropy Evaluation Mode” (SoT template)

Paste this prompt (or embed it in a wrapper doc) whenever you want entropy evaluation.

## Prompt (verbatim)

**Task:** Evaluate the attached steering document using the agreed definition of **LLM-first Document Entropy**.

**Binding definitions:**  
Entropy = how many *plausible* ways you can interpret and comply with the document without obviously violating it — across multiple steps/turns.
Off-path surface = places where multiple “compliant” paths exist that quietly leave the intended loop/invariants over turns.

**Output:**
1) **Felt entropy score (0–5)** and one-sentence “why it feels that way”
2) **Rubric scores (A–E, 0–5 each)**: Ambiguity, Degrees of freedom, Off-path surface, Adversarial surface, Cost of wrong path
3) **Top 3 entropy sources**: quote the exact phrases/sections that create branching
4) **Top 3 off-path attractors**: where you’re likely to wander over multiple turns
5) **Smallest possible edits (max 5 bullets)** that would meaningfully lower entropy *without increasing DBR*
6) **Your most likely failure mode** (how you would get it wrong)
7) **Delta statement:** “If you accept my edits, felt entropy score drops from X/5 → Y/5 because ____.”

Constraints:
- Be blunt and practical.
- Prefer minimal text changes over adding new sections.
- If something is unclear, state assumptions briefly and proceed.

---

# 7) “Trust the vibe,” but don’t confuse it with alignment

The model’s felt response is real and useful — but it can optimize for:
- “pleasant to comply with”
over
- “robust against going off-path and adversarial content”

So: treat the felt entropy read as the primary signal,
and the rubric + quoted entropy sources as the accountability layer.

---

# 8) Model variance: “portability entropy” (optional but powerful)

Different models may disagree about entropy for the same doc.
That disagreement is itself a metric:

**Portability entropy** = how much different models’ felt entropy reads diverge.

Low portability entropy ⇒ doc is robust across models.  
High portability entropy ⇒ doc is fragile / model-specific.

Use this when you care about migrating models or supporting multiple runtimes.

---

# 9) About “regression testing”

Heavy statistical regression across many runs is often overkill for this use-case.

However, a *light* sentinel check can still be valuable as drift monitoring:
- same doc
- same evaluation prompt
- occasional spot checks after model updates or major doc edits

This is not “proving correctness.”
It’s a smoke alarm: “the doc no longer feels low-entropy to the current runtime.”

---

# 10) DBR guardrail (keep entropy reduction from becoming the problem)

Entropy reducers must be assessed for DBR risk:
- more rules can reduce branching but raise cognitive overhead
- more structure can reduce drift but increase “form-filling” and brittleness

Rule of thumb:
- reduce branching first by tightening intent + boundaries + minimal skeleton
- only then add more structure, and only if it buys clear drift reduction

Minimal reducer checklist:
- name the object of work
- constrain the output corridor
- define conflict tie-breaks
- make acceptance checks explicit
- add drift anchors for multi-turn work

---

# 11) How to use this SoT going forward

When creating derivatives (prompts/docs/specs):
- Keep the **binding definition** intact.
- Keep the **evaluation mode prompt** intact (or reference it verbatim).
- Add domain-specific invariants as needed, but keep them few.
- Treat “entropy” as a *steering lens* and “drift” as an *observable failure mode*.
