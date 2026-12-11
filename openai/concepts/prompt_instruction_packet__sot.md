---
title: Prompt Instruction Packet — Source of Truth
pip_type: STANDARD
pip_scope: per_task
pip_priority: governing
llf_profile: executable_complex
standard_id: prompt_instruction_packet
version: v5
status: active
last_pip_update: 2026-07-26
purpose: >
  Define Prompt Instruction Packet (PIP) as the assistant-operational Markdown artifact family
  used for instructions, processors, commands, runbooks, schemas, probes, standards,
  source authorities, references, and related operational documents.
---

# Prompt Instruction Packet — Source of Truth

## Purpose

A **Prompt Instruction Packet (PIP)** is an assistant-operational Markdown artifact intentionally attached, loaded, routed to, or invoked to control, shape, validate, or supply authoritative or supporting context to assistant execution.

PIP is the artifact family. `pip_type` identifies the document's primary operational job inside that family. Activation describes when the PIP is used and remains separate from both family membership and subtype.

## Core definition

A Markdown artifact is a PIP when its maintained purpose includes assistant operational use. The family includes direct runners and non-running authority or reference carriers deliberately supplied to govern or support execution. Material written only for human background remains non-PIP.

Planner-owned durable work-unit state is outside the PIP family when `openai/concepts/planner_work_unit_lifecycle__sot.md` positively recognizes the target as a plan or task container, contained step state reviewed through its owning container, or another adopted state/detail carrier. Reading, resuming, executing, validating, or reviewing that state does not convert it into a PIP.

This exclusion does not follow from `_plans/`, `.plan.md`, `STEP`, Planner-package location, frontmatter, or planning vocabulary. Planner notes, helpers, unrelated lookalikes, and file-backed step-detail proposals not yet adopted by the Planner lifecycle owner remain classified by maintained purpose.

A PIP normally contains one or more of these operational features:
- source authority, operational reference, or precedence rules
- trigger, activation, or invocation rules
- input or target-selection rules
- ordered run corridor, decision gates, or mode switches
- output contract or schema
- stop, blocker, escalation, or uncertainty behavior
- mutation, write, or side-effect policy
- validation, acceptance, or receipt requirements

A document does not need all of these features and does not need to be the runner. Its assistant-facing operational purpose must be explicit enough to distinguish it from human-only background material.

## Relationship to SoT

A Source of Truth (SoT) describes source-authority role: it owns full doctrine, rationale, definitions, examples, decisions, and edge cases. PIP describes assistant-operational family membership. `pip_type` separately describes the document's dominant operational job.

One file may be both a SoT and a PIP. Classify that file by operational job under `openai/concepts/prompt_attachments_types.md`; source authority is not a `pip_type`.

When a long SoT becomes impractical to use directly for execution, derive a dedicated runner PIP and keep the SoT as the reference authority.

## Relationship to AOS

PIP family membership and AOS classification are compatible dimensions. `openai/concepts/sot_derivatives/always_on_consult_standard__sot.md` owns AOS as the compact per-turn artifact class, including its viability, escalation, and naming rules.

An AOS intended for assistant operational use is also a PIP and uses `pip_scope: always_on`. Include `activation: always_on` only when that maintained invocation posture is explicit; apply the narrower AOS owner for the remaining class-specific contract.

## Relationship to triggered execution

A triggered PIP runs only when an explicit trigger, command, workflow event, or user request invokes it.

PIP identifies the artifact family; it does not erase narrower triggered-processor or AOR distinctions. `openai/concepts/sot_derivatives/triggered_processor_standard__sot.md` owns those distinctions and their role-specific naming. When maintained invocation posture is part of the artifact contract, record one value:
- `activation: triggered`
- `activation: command`
- `activation: manual`
- `activation: workflow_event`

## Relationship to compilers

A compiler transforms a human-intended reference document or large SoT into an AI-intended operational artifact.

Classify compiler output by maintained purpose. Output intentionally supplied for assistant operational use is a PIP, including non-running reference output normally classified as `pip_type: REFERENCE`. Output intended only for human background is non-PIP.

When `openai/concepts/runbook__sot.md` governs a compiler-generated executable derivative, that narrower SoT owns its executable subtype: use `pip_type: RUNBOOK` whether invocation is command-shaped, manual, triggered, or workflow-event based. Include activation metadata only when the governing source explicitly supplies that posture.

Compiler outputs should carry version in metadata, not in the filename, unless a lane-specific archival convention requires versioned snapshots.

## Naming convention

Use `<subject>__pip.md` as the default only when no narrower artifact owner requires a role-specific filename.

A processor, AOS, AOR, runbook, or other maintained subtype may use the naming convention owned by its narrower source. Those role names are not redundant when they communicate the active contract.

Keep version in frontmatter and use a stable current filename by default:

```yaml
version: v1
```

A narrower owner or lane-specific archival convention may require versioned filenames or snapshots. The narrower rule governs that artifact.

## Ownership of `pip_type` and shared metadata

This SoT owns PIP family membership, separation of family/type/activation/scope/priority/profile dimensions, shared metadata-key semantics and value domains other than the `pip_type` enum, narrower-owner deference, and the compatibility STOP.

`openai/concepts/prompt_attachments_types.md` owns the closed `pip_type` taxonomy, type meanings, dominant-job classification, genuine secondary types, ambiguity behavior, and legacy-label mappings.

`openai/execution_spec/pip_processor.md` applies both owners and owns classification-and-mutation mechanics only. It does not define or extend PIP family meaning or `pip_type` semantics.

If either required owner is missing, or the family source, taxonomy, and processor disagree on a contract they share, classification and mutation stop until the owners are synchronized.

A narrower subtype owner may strengthen conformance for artifacts of an existing type but does not silently add, rename, or reinterpret a `pip_type` value.

## Shared metadata contract

| Field | Requirement | Condition or value |
| --- | --- | --- |
| `title` | required | human-readable title |
| `pip_type` | required | value owned by `openai/concepts/prompt_attachments_types.md` |
| `pip_scope` | required | `always_on` or `per_task` |
| `pip_priority` | required | `governing` or `supporting` |
| `llf_profile` | conditional | complex navigation applies or a narrower governing source requires a profile; `executable_complex` or `nav_only_reference` |
| `standard_id` | required | stable artifact identifier |
| `version` | required | `v<N>` |
| `last_pip_update` | required | `YYYY-MM-DD` |
| `activation` | conditional | maintained invocation posture is explicitly established; one of `always_on`, `triggered`, `command`, `manual`, `workflow_event`, or `reference_only` |
| `source_reference` | conditional | the target is derived from another artifact |
| `source_reference_sha256` | conditional | a source reference exists and its hash is available |
| `aos_companion` | conditional | a paired always-on surface exists and the pointer is useful |
| `reference_sot` | conditional | a paired reference source exists and the pointer is useful |
| `status` | optional | changes interpretation or maintenance |
| `purpose` | optional | changes interpretation or maintenance |

Only absence of a required field is a shared-metadata conformance failure. Emit a conditional field only when its condition is positively established; its absence does not block classification or mutation. Conditional metadata remains absent when its value would require invention.

`activation: always_on` requires `pip_scope: always_on`; other activation values normally use `pip_scope: per_task`. Record project, lane, or other targeting in owner-specific metadata rather than adding values to `pip_scope`.

Shared semantics:
- `pip_priority: governing` means the PIP constrains execution, output, acceptance, or continuation; `supporting` means it informs without controlling those outcomes.
- When complex navigation applies, use `executable_complex` unless `nav_only_reference` is positively established. When complex navigation does not apply, omit `llf_profile`. `nav_only_reference` remains limited to data- or navigation-oriented reference material with no operational procedure, transformation, or content-enforcement rules.
- `standard_id` is the stable artifact identifier; `version` identifies its maintained contract version; `last_pip_update` records the latest PIP-contract update.
- `pip_type` and `pip_secondary_types` are interpreted only through `openai/concepts/prompt_attachments_types.md`.

## Classification routing

Use these rules in order:

1. Apply narrower-owner family boundaries first. A target positively recognized by the current Planner lifecycle owner as durable work-unit state is non-PIP even when an assistant uses it operationally. Otherwise decide family membership here; when maintained purpose does not include assistant operational use, classify the document as non-PIP and stop.
2. For a PIP, load `openai/concepts/prompt_attachments_types.md` and apply its dominant-job classification and ambiguity rules exactly.
3. Apply a narrower owner when one governs conformance for the selected type. Compiler-generated executable derivatives governed by `openai/concepts/runbook__sot.md` additionally follow that Runbook contract.
4. After `pip_type` is resolved, populate every required shared field and each conditional field whose condition is positively established.
5. If a required owner is missing, the taxonomy and processor disagree, or no dominant operational job can be resolved, stop classification and mutation.

## Examples

These examples include `activation` because each maintained invocation posture is explicit.

A command-invoked compiler-generated executable derivative is a PIP with:

```yaml
pip_type: RUNBOOK
pip_scope: per_task
activation: command
```

A complex analysis execution method compiled from a large SoT is a PIP with:

```yaml
pip_type: RUNBOOK
pip_scope: per_task
activation: triggered
```

A compact per-turn companion for the same method is a PIP with:

```yaml
pip_type: STANDARD
pip_scope: always_on
activation: always_on
```

## Non-goals

This SoT does not require immediate migration of historical metadata or filenames.

This SoT does not make all Markdown files PIPs. Human-facing notes, meeting baselines, research packs, and handoffs remain non-PIP unless their maintained purpose includes assistant operational use.

## Migration guidance

When updating older terminology or metadata:
- classify each PIP through the current closed set owned by `openai/concepts/prompt_attachments_types.md`
- treat SoT as source authority rather than a `pip_type`, and reclassify legacy `pip_type: SOT` by dominant operational job
- classify compiler-generated executable derivatives as `pip_type: RUNBOOK`; include `activation` only when the maintained invocation posture is explicit
- synchronize the taxonomy owner and processor in one accepted change when a type is added, removed, or redefined; change this family source only when family membership or shared metadata semantics also change
- use `pip_scope: always_on | per_task`; record project or lane targeting in owner-specific metadata
- retain AOS, AOR, processor, runbook, and other role-specific names when their narrower owner requires them
- keep version in metadata by default; follow narrower-owner or archival snapshot rules when they require versioned filenames
