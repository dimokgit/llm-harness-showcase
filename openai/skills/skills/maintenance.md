# Skill Maintenance Processor

## Purpose

Maintain repo-local skill packages under `openai/skills/` through one repeatable source-owner-aware workflow.

This processor owns skill-maintenance procedure and synchronization checks. It does not own skill meaning, the operational type taxonomy, or task-specific behavior.

## Status

- status: `durable_execution_spec`
- standard_id: `skill_maintenance_processor`
- version: `v1`
- default_mode: `report_only`
- command_entrypoint: `\WIKI \SKILL`
- source_owner: `openai/skills/skills/maintenance.md`

## Authority boundary

Use these owners:

- `openai/concepts/skill_type__sot.md` owns valid `skill_type` values and classification rules;
- each target `openai/skills/*/SKILL.md` owns its task-specific behavior and authoritative `name` and `description`;
- `openai/skills/skills_registry.md` is generated discovery metadata only;
- `openai/skills/skills/registry_generator.md` owns complete registry rebuild procedure;
- `openai/skills/skill_type_materialization.md` records adoption state without defining type meaning;
- this processor owns maintenance sequencing, mutation gates, synchronization checks, validation, and receipts.

Do not copy taxonomy definitions or task-specific skill doctrine into this processor.

## Scope

Included:

- `openai/skills/*/SKILL.md`;
- package-local references, scripts, agents, or assets when the requested skill change requires them;
- synchronization surfaces that describe or route the maintained skill.

Excluded:

- `.github/skills/`;
- installed, external, or third-party skills;
- binary `.skill` package inspection unless separately authorized;
- destructive package rename, move, merge, or delete operations; owner-preserving support-owner relocation is allowed only through the bounded rule below.

## Command surface

Ordinary natural-language requests to change an existing skill are maintenance requests; they do not require a dedicated command action.

### `HELP`

Return supported actions, required sources, mutation rules, stop conditions, and receipt shape. Write nothing.

### `CLASSIFY <skill-path>`

Determine or validate the target's primary `skill_type` from its dominant owned result. Report-only by default.

### `REVIEW <skill-path> [for <concern>]`

Review skill-specific conformance: activation, ownership, delegation, terminal result, operational type, and synchronized surfaces. Report-only by default.

Skill-maintenance `REVIEW` returns its native skill-specific result.

- when selected by an existing outer Review invocation, return that result to the outer invocation, which owns the remaining routes in its fixed route set;
- when invoked directly, return the result and end the invocation. If the direct request also names a broader architecture, maintainability, exception, or refactor concern, state that the broader review was not run and provide the exact `\REVIEW <skill-path> for <concern>` next action.

### `CREATE <name-or-path> [for <owned-capability>]`

Design a new repo-local skill package and its synchronized surfaces. Do not create files unless the user explicitly authorizes the patch.

### `MATERIALIZE <skill-path>`

Add or correct the target's `skill_type` declaration and update `openai/skills/skill_type_materialization.md` in the same change set. Requires explicit patch authorization.

### `AUDIT [<skill-path> | ALL]`

Check one skill or the in-scope skill lane for classification drift, ownership blur, missing synchronization, and stale routing. Report-only by default.

## Required sources

Always read:

1. `openai/concepts/skill_type__sot.md`.

Read when applicable:

- the target `SKILL.md` and the smallest package-local context required by the action;
- `openai/skills/README.md`;
- `openai/skills/skill_type_materialization.md`;
- `openai/skills/skills/registry_generator.md` and `openai/skills/skills_registry.md` when top-level skill membership, `name`, `description`, or discovery-registry synchronization is affected;
- `openai/wiki/skills/route-map.md` and `openai/wiki/skills/routing-audit.md` when package presence, source routing, trigger/ownership boundaries, or inventory claims change;
- `openai/concepts/runbook__sot.md` before accepting `skill_type: runbook`;
- `openai/concepts/prompt_instruction_packet__sot.md` when `pip_type`, activation metadata, or executable Markdown classification changes;
- every delegated source owner that carries load-bearing behavior for the target skill.

If a required source is missing or unreadable, stop and report the exact blocker. Do not reconstruct its rules from memory or nearby summaries.

## Material-change gate

Re-evaluate the target against `skill_type__sot.md` when a change affects any of these surfaces:

- activation or trigger boundary;
- owned result or terminal behavior;
- ownership or delegation;
- lifecycle or cross-unit state responsibility;
- `skill_type`, `skill_traits`, `pip_type`, or activation metadata;
- responsibility split, merge, or extraction.

A wording-only change that affects none of those surfaces does not require reclassification. Record that the material-change gate did not fire.

## Maintenance procedure

1. Parse the action and normalize the target to an in-scope repo-relative path.
2. Read the required sources for that action.
3. State the target skill's bounded capability and dominant owned result.
4. Apply the material-change gate.
5. When the gate fires, determine the primary type from `skill_type__sot.md` and compare it with the declared type.
6. Check that the skill owns only its bounded result and does not absorb doctrine owned elsewhere.
7. Check activation, ownership, delegation, and terminal result for internal agreement.
8. Determine the smallest synchronized change set.
9. Apply mutations only when the action and user authorization permit them.
10. Validate the target and every synchronized surface before reporting completion.

## Synchronization rules

### Owner-preserving relocation

An authorized skill update may relocate an existing maintained skills-domain support owner into the target skill package only when all of these are true:

- a governing accepted decision supplies the exact source -> destination map;
- the destination does not already exist;
- the move preserves the owner's behavior and authority; only path/self-location wording and maintained references may change as part of the relocation;
- every active maintained reference and routing/synchronization claim affected by the path change is updated in the same mutation sequence;
- the source disappears only because it was moved to the destination; no merge, content deletion, or package rename is performed;
- validation proves the destination exists, the old source path is absent, and no active maintained reference still depends on the old path.

This exception does not authorize general file moves or destructive package lifecycle operations.

### Create

A new maintained skill normally requires one focused change set containing:

- the new `SKILL.md` and required package-local resources;
- one `openai/skills/README.md` inventory row;
- one `openai/skills/skill_type_materialization.md` row;
- skills wiki source routing and audit updates when the new source is intended to be discoverable through that lane;
- one complete `openai/skills/skills_registry.md` rebuild through `openai/skills/skills/registry_generator.md` after the new live skill exists.

Do not create placeholder references, scripts, agents, or assets merely to reserve structure.

### Update

Update only the surfaces whose claims changed.

Examples:

- behavior-only change with stable `name` and `description`: target package only;
- changed `name` or `description`: target `SKILL.md` plus a complete discovery-registry rebuild;
- changed dominant owned result: target `SKILL.md`, materialization tracker, and affected routing/inventory claims;
- changed package identity or source presence: README, route map, routing audit, and discovery registry also require reconciliation.

### Discovery registry

`openai/skills/skills_registry.md` is a generated projection, not a skill-content owner. Whenever an authorized maintenance action changes live top-level skill membership, `name`, or `description`, run `openai/skills/skills/registry_generator.md` after the source mutation and before treating the registry as current. Changes that leave those three discovery inputs unchanged do not require regeneration.

### Materialize

When a skill declares or corrects `skill_type`:

1. validate the declaration against `openai/concepts/skill_type__sot.md`;
2. update the target `SKILL.md`;
3. update the corresponding tracker row from `pending` to `declared`, or correct its target type and basis;
4. keep the tracker descriptive rather than authoritative.

The declaration and tracker update belong in the same change set.

## Mutation policy

- `HELP`, `CLASSIFY`, `REVIEW`, and `AUDIT` are report-only unless the user separately authorizes a patch.
- `CREATE` and `MATERIALIZE` require explicit patch authorization before writing; ordinary skill updates also require explicit patch authorization before writing.
- Preserve unrelated worktree changes.
- Do not stage or commit unless separately requested.
- Do not rename, move, merge, or delete a skill package; only the bounded owner-preserving support-owner relocation above is allowed.

## Validation

For every maintenance action, verify the applicable conditions:

- required sources were read;
- the target path is in scope;
- exactly one valid primary `skill_type` is declared when materialized;
- the declared type matches the dominant owned result;
- activation, ownership, delegation, and terminal result do not conflict;
- delegated doctrine remains in its owning source;
- README, materialization, route-map, routing-audit, and discovery-registry claims are synchronized when affected;
- when registry regeneration is required, its membership and every projected `name` and `description` match the same live skill sources used for generation;
- local links and destination paths resolve;
- line endings and final newline are preserved for edited existing files;
- the final scoped diff contains one coherent maintenance story.

## Stop conditions

Stop and report when:

- the target is outside `openai/skills/`;
- the dominant owned result cannot be resolved;
- two operational types remain equally primary;
- required source doctrine is missing or conflicting;
- the requested change would require a package rename/move/merge/delete or a relocation that does not satisfy the bounded owner-preserving relocation rule;
- mutation is requested without the required patch authorization;
- synchronization would overwrite unrelated dirty work.

## Output receipt

End with:

```text
Skill maintenance result:
- action:
- target:
- owned result:
- declared skill_type:
- evaluated skill_type:
- classification status:
- required owners read:
- synchronized surfaces:
- files changed:
- validation:
- blockers:
- next action:
```

Use `not_declared`, `not_applicable`, or `none` instead of inventing values.

## Non-actions

This processor does not:

- define skill-type meanings;
- replace the target skill's task-specific behavior;
- make wiki a source owner;
- treat the materialization tracker as taxonomy authority;
- patch merely because a review found an issue;
- inspect binary `.skill` packages by default;
- maintain `.github/skills/`;
- authorize destructive package lifecycle operations or unbounded file relocation.
