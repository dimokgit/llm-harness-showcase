---
artifact_role: planner_stale_plan_removal
owner_skill: openai/skills/planner/SKILL.md
status: active
---

# Stale Plan Removal

This document supplies plan-specific retain-or-remove criteria and exact-change-set guidance. Scope incorporates those insights within the ordinary `\SCOPE \STALE` workflow and owns the resulting evidence gathering, analysis, validation, recommendation, and report.

**Repository cleanliness is an affirmative cleanup objective.** Remove an unnecessary finalized closed plan once future-useful knowledge has a maintained owner and deletion safety is established; retaining a smaller closed file is not itself a successful permanent outcome. A plan's historical record remains available in Git history.

Require affirmative evidence that one exact plan or bounded same-story cluster still needs to exist. A current active plan may earn RETAIN by owning unfinished work. A finalized closed plan earns RETAIN only through a demonstrated necessary continuing role that cannot be fulfilled by current maintained owners or a successor; name that role and the independent evidence for it. Mere references, closure records, historical chronology, or compaction do not prove continued necessity.

Use current user decisions, maintained source documents, current code and tests, newer plans, and maintained references. Read another plan's current status from its live owner; treat time-bound historical references as provenance rather than current authority. Do not infer removal from age, closure state, or size alone.

When continued necessity is proven, recommend RETAIN with its exact evidence. Otherwise pursue REMOVE: verify that future-useful knowledge has a maintained owner, classify inbound references as live dependencies, actionable routing, or time-bound historical mentions, and work out the smallest safe reference corrections. Historical path mentions alone are not deletion blockers; reconcile routine references within the authorized cleanup scope rather than indefinitely preserving the plan or asking the user to decide. If deletion safety is verified, recommend REMOVE with the exact plan files and reference changes. Report BLOCKED only for a concrete unresolved knowledge-preservation, live-dependency, reference-migration, or mutation-safety obligation after the bounded investigation, naming the exact correction or additional authority actually required. BLOCKED is not RETAIN or permission to abandon model-owned cleanup work.

Use `openai/skills/planner/relevance_gate.md` when the question is specifically whether an active container remains trustworthy as current reasoning context.

When removal is recommended, include associated deprecated `*.handoff.md` files in the proposed change set without reading or preserving their contents.

Traceability: output *this* file name to the chat.
