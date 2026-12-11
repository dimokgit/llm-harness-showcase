---
pip_type: STANDARD
pip_scope: per_task
pip_priority: governing
llf_profile: executable_complex
standard_id: mermaid_representation
version: v10
last_pip_update: 2026-08-05
title: Mermaid Representation — SoT
source_reference: mermaid_processor + mermaid_preference__aos + always_on_consult_standard__sot + xref_processor__aos + llm_document_clarity + llm_first_mechanical_expression__sot
---

# Mermaid Representation — SoT

## Purpose
Define when Mermaid adds structural information distinct from the canonical expression of a load-bearing mechanic and which Mermaid family best carries that structure.

This file is the long reference layer for Mermaid augmentation. It carries the full meaning, rationale, edge cases, and subject vocabulary that shorter consult and review artifacts can derive from.

## Scope
Use this subject doctrine for rule units, sections, sub-sections, control-flow sections, architecture notes, interaction notes, state/rules notes, schema notes, and timeline notes.

## Ownership boundary
For every load-bearing mechanic, first apply [LLM-First Mechanical Expression — SoT](llm_first_mechanical_expression__sot.md) to create one canonical expression as precise pseudocode or concise mechanical prose.
This SoT governs only whether Mermaid adds distinct structural information and how that Mermaid representation is shaped.
Mermaid does not replace the canonical expression.

## Core convention
Start from the canonical expression and add Mermaid only when it carries distinct structural information.

Use the smallest faithful diagram that adds structure without restating the canonical expression.
Keep wording, scope, caveats, obligations, definitions, interpretation, and acceptance in the canonical expression.
Prefer structural separation before diagram expansion when the unit only feels mixed because unlike rule types were packed together.

## Core terms
- **Unit** — the exact text span whose Mermaid augmentation is being chosen or reviewed.
- **Real purpose** — what a capable LLM actually needs to understand, decide, or execute after reading the unit.
- **Dominant pressure** — the unit’s main load: `narrative | workflow | sequence | state | topology | schema | timeline | mixed`.
- **Canonical expression** — the one precise pseudocode or concise mechanical prose representation required for a load-bearing mechanic.
- **Non-diagram residue** — meaning that would be lost, flattened, or made unsafe if carried by Mermaid.
- **Mermaid augmentation** — an optional diagram that carries structural information distinct from the canonical expression.
- **Mermaid fit** — how naturally the distinct structural information maps to a Mermaid family without distortion.
- **Mermaid family** — the Mermaid family in use or being recommended, such as `flowchart`, `sequenceDiagram`, or `stateDiagram`.

## Mermaid decision corridor
Mermaid choice begins only after the canonical expression exists.

Use this order:
1. state what the reader must understand, decide, or execute
2. confirm the canonical expression owns the load-bearing mechanic
3. identify the dominant pressure
4. identify structural information not already carried by the canonical expression
5. check what non-diagram residue must remain in the canonical expression
6. check whether Mermaid fit is strong enough to carry the distinct structure
7. add the smallest faithful Mermaid diagram or add none

### Dominant-pressure map
Use this map to identify the unit’s main load:
- **narrative** — meaning, rationale, policy, caveats, interpretation
- **workflow** — ordered steps, routing, branching, control-flow sections
- **sequence** — actors exchange messages over time
- **state** — named states and transitions dominate
- **topology** — components and relationships dominate
- **schema** — entities, fields, types, or structural relationships dominate
- **timeline** — dates, phases, or durations dominate
- **mixed** — more than one pressure is genuinely load-bearing

A unit is not mixed just because canonical expression and structure coexist. It is mixed when more than one pressure is genuinely load-bearing and forcing one representation would distort meaning.

### Non-diagram-residue signals
Strong signals for non-diagram residue:
- exceptions
- compliance nuance
- scope boundaries
- interpretation
- reasons and trade-offs
- operational cautions
- definitions that would become ambiguous in diagram form

High non-diagram residue limits Mermaid to a narrow augmentation.
Low non-diagram residue does not authorize Mermaid alone; the canonical expression remains required.

### Mermaid-fit check
Mermaid fit is strong when nodes, edges, actor exchanges, states, boundaries, or dates carry distinct structure not already expressed canonically.

Mermaid fit is weak when diagramming would mainly repackage the canonical expression without adding structural information.

If Mermaid fit is weak, do not add Mermaid.

### Default outcomes
- **`no_mermaid`** — use when no distinct structural information exists or Mermaid fit is weak.
- **`canonical_plus_mermaid`** — use when distinct routing, interaction, transition, topology, schema, or chronology structure exists and Mermaid fit is strong.
- **structural separation before diagram expansion** — use when the unit only feels mixed because unlike rule types were packed together.

Default split:
- keep behavior, obligations, invariants, caveats, definitions, interpretation, and acceptance in the canonical expression
- use Mermaid only for distinct routing, transition, interaction, topology, schema, or chronology structure

If the real purpose cannot be stated cleanly, narrow the slice before adding Mermaid.

## Strict-navigation doctrine
When strict navigation semantics matter, encode required destinations in the canonical expression through explicit anchors and canonical `§id` references; Mermaid may additionally expose distinct route topology.

This file defines when Mermaid adds navigation structure. Exact anchor insertion, xref migration, and compile-style navigation validation belong to `xref_processor`.

### Navigation terms
- **Anchor** — a referenced `##+` heading that declares `(anchor: id)`.
- **Anchoring rule** — `§id` means “jump to the heading that declares `(anchor: id)`”.
- **Strict navigation semantics** — a case where correct execution depends on explicit anchors and canonical `§id` references rather than loose wording recovery.
- **Call surface** — a Mermaid node that visualizes one canonical `§id` route.
- **Edge-borrowed activation** — the canonical expression relies on graph nodes or edges instead of owning its activation condition.
- **Title-matching leakage** — successful routing depends on guessing a heading or node text instead of using an explicit anchor and canonical `§id` reference.

Do not rely on loose section mentions when one explicit anchored destination is required.
Do not rely on heading-title recovery when an explicit anchor and canonical `§id` reference exist or should exist.

### Call-surface doctrine
When an added Mermaid node depicts a canonical execution target, represent it as a call surface rather than an unlinked label.

`flowchart` default:
- `[[call §anchor_id]]`

Other families should use syntax valid for that family. If call-surface semantics are materially better served by a different family, treat that as a separate family-change decision.

### Routing and payload ownership
Keep route selection and required destinations in the canonical expression.
Use Mermaid only to expose distinct route topology.
Use the anchored heading to own the canonical destination and payload.
Use the corresponding `§id` reference to make the destination explicit in the canonical expression.
Do not duplicate the full canonical payload inside the node label.

### Edge-borrowed activation
State activation in the canonical expression; do not make it depend on graph coordinates, edges, or call surfaces.

### Title-matching leakage
Treat title-matching leakage as a navigation defect when correct routing depends on matching a heading or node label by wording instead of using an explicit anchor and canonical `§id` reference.

## Subsection-local mixed-carrier doctrine
When the reviewed unit is a section or subsection inside `canonical_plus_mermaid`, inspect the immediately adjacent Mermaid block and the adjacent canonical-expression owners that participate in the same corridor.

A local subsection may fail even when the document's overall augmentation choice is correct.

Judge whether the target unit:
- owns canonical payload
- states route selection when behavior depends on it
- or duplicates canonical behavior without adding distinct structure

Prefer the canonical expression as the behavior owner and use Mermaid as a thin structural augmentation.

Treat shadow diagramming as a local defect when Mermaid restates canonical behavior without adding distinct structural information.

## Mermaid-family doctrine
Choose the smallest Mermaid family that matches the actual structural load.

### `flowchart`
Prefer for:
- routing
- branching
- control-flow sections
- call surfaces
- ordered operational flow where state identity is not the main load

### `sequenceDiagram`
Prefer for:
- actor interaction
- message exchange
- request/response corridors
- handoff timing between parties or systems

### `stateDiagram`
Prefer for:
- named states
- transition-driven behavior
- lifecycle modeling where state identity is load-bearing

### `erDiagram` or `classDiagram`
Prefer for:
- schema structure
- entity/type relationships
- field-oriented or type-oriented structural views

### `timeline` or `gantt`
Prefer for:
- chronology
- phases
- dates
- durations

### `architecture`
Prefer for:
- grouped systems
- layered components
- service boundaries
- structural environment views

## Family-change doctrine
Preserve the current Mermaid family unless a separate family-change decision is made.

Changing family is a representation change, not a local node rewrite.
Do not import syntax from one family into another.
Do not use a family-specific shape as a hidden shortcut when the actual recommendation is to move to a different family.

When a family change is recommended, support it with one short sentence that states why the new family fits better.

Good family-change reason:
- the unit’s real job is routing to explicit anchors, so `flowchart` fits better than `stateDiagram`

Bad family-change reason:
- a convenient shape from another family looks cleaner here

## Control-variable doctrine
A **control variable** is a local variable introduced in a control-flow section when one early classification result is reused later and materially simplifies the section.

Use one only when it reduces repeated predicates or materially clarifies the corridor.

Good use:
- `mode = Standalone | Lineage` after one early classification, when later routing branches reuse that value

Bad use:
- introducing a variable that only renames a local decision without reducing repeated predicates or clarifying control flow
- using a control variable to replace a real routed destination that still needs its own explicit anchor

## Anti-patterns
Avoid these failure modes:
- **decorative Mermaid** — the diagram restates the canonical expression without adding distinct structure
- **false crispness** — diagramming makes caveated or policy-heavy content look more certain than it is
- **canonical-payload dumping into nodes** — node labels become substitutes for the canonical expression
- **mixed-load collapse** — Mermaid is forced to own behavior that belongs in the canonical expression
- **silent family drift** — a patch effectively changes Mermaid family without saying so
- **call-surface overreach** — decisions, states, or results are rewritten into call surfaces just for visual consistency
- **edge-borrowed activation** — canonical activation is outsourced to graph coordinates instead of semantic ownership
- **title-matching leakage** — routing depends on wording recovery instead of explicit anchors and canonical `§id` references
- **shadow diagramming** — Mermaid re-states route selection, branch predicates, or route-specific callees without adding distinct structural information
- **ceremonial analysis** — a tiny obvious unit gets unnecessary representation debate

## Compact examples
### Example: no Mermaid
A section defining legal scope, exceptions, and acceptance language stays in canonical prose when a diagram would add no distinct structural information.

### Example: Mermaid augmentation
A control-flow section keeps routing behavior in canonical pseudocode or mechanical prose and may add Mermaid when graph structure carries distinct routing information.

### Example: split responsibility
A runbook with real branching structure keeps exact behavior and obligations in the canonical expression while Mermaid shows distinct branch topology.

### Example: strict navigation
Good:
- `C[[call §baseline_resolver]]` when the canonical expression already names `§baseline_resolver` and the graph adds route topology

Bad:
- `C[Baseline resolver]` when the node depicts one explicit anchored destination

### Example: family change
Good:
- recommend `flowchart` instead of `stateDiagram` when the added structure is routing between explicit anchors rather than named lifecycle states

Bad:
- keep `stateDiagram` but smuggle in a `flowchart`-style call-surface shape because it feels convenient

### Example: shadow diagramming
Bad:
- a flowchart repeats the Standalone vs Lineage branch without adding structural information beyond the canonical expression

Good:
- canonical pseudocode owns the branch selection, and a flowchart is added only when it reveals distinct route topology

## Review questions
Use these questions when Mermaid augmentation is contested or high-impact:
- what is the unit’s real purpose
- what canonical expression owns the load-bearing mechanic
- what distinct structural information would Mermaid add
- what non-diagram residue must remain canonical
- is Mermaid adding structure or only repackaging the canonical expression
- is strict navigation semantics present
- does this subsection own canonical behavior or borrow it from nearby Mermaid
- would deleting Mermaid remove distinct structure or only duplicate representation
- is ownership stated explicitly enough to preserve the boundary
- is the current family still the best fit
- would structural separation clarify the unit before any diagram is added

## References
- `llm_first_mechanical_expression__sot.md` — owns the canonical expression of every load-bearing mechanic
- `mermaid_markdown_digest.md` — syntax and affordance reference
- `llm_first_rule_type__aos.md` — consult when deciding whether the rule shape should stay semantic or move into deterministic structures
- `positive_rule_bias__aos.md` — consult when representation churn is being caused by defensive negative-rule clusters
- `xref_processor__aos.md` — consult when stable intra-doc navigation matters beyond local Mermaid augmentation
