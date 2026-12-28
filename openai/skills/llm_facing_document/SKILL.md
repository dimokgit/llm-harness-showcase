---
name: llm_facing_document
description: >
  Apply scope-preserving Markdown authoring on every creation or update: isolate
  genuinely distinct execution roles, preserve cohesive documents otherwise,
  and use the heuristic-autonomy lens for LLM-steering content.
skill_type: workflow
---

# LLM-Facing Document Authoring

Own the authoring-time structure decision for a Markdown file. Loading this skill never
grants permission to edit a file or expands the authorized change.

## Authoring

For each Markdown file being created or updated:

1. Preserve the document's governing authority, intent, and authorized edit scope.
2. If it guides LLM judgment or execution, read and apply
   `openai/execution_spec/llm_document_heuristic_autonomy__lens.md` in full.
3. If the document has **distinct execution roles**:
   - Keep a small root that identifies the active role and routes it to one
     canonical role reference, retaining genuinely shared instructions.
   - Let each role reference own its own workflow; load only the selected
     role's instructions during execution.
   - Distinct sections, topics, or possible methods alone do not establish
     distinct execution roles.
4. Otherwise, preserve the cohesive document rather than introducing a router.
5. Put each Markdown prose sentence on its own source line, using a trailing `\` between sentences.\
   Leave fenced blocks unchanged.

For an unrelated update to an existing document, report material structural issues
that exceed the authorized scope without silently broadening the patch.

## Ownership and completion

This skill owns Markdown authoring judgment, not subject doctrine or independent
review. The existing nugget corpus and source owners remain
authoritative. `openai/skills/review/SKILL.md` retains independent review and
validation routing; this skill creates no mandatory review cadence.

Return the requested Markdown change under its existing authoring owner, or
report the scope boundary when the needed correction is not authorized.
