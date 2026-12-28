---
artifact_role: planner_closed_plan_reconciliation
owner_skill: openai/skills/planner/SKILL.md
status: active
---

# Planner Closed-Plan Reconciliation

## Purpose

Mine one exact closed Planner plan for knowledge that is useful to future development, ensure that knowledge has a live maintained owner, then reduce historical residue to the smallest closed-plan form allowed by Planner lifecycle rules.

The goal is not to preserve decision history. Preserve reasoning only when losing it could make future development repeat a known mistake, weaken an intentional contract, cross an ownership boundary, or forget a condition that governs when a decision should be reconsidered.

## Invocation

```text
\PLAN \REC <repo-relative-closed-plan-path>
```

Plain `\PLAN \REC` is report-only. Repository mutation requires separate explicit patch authorization in the same request or a later request. Staging and commit remain separately authorized operations.

## Authority boundary

- `openai/concepts/planner_work_unit_lifecycle__sot.md` owns the mechanically required closed-plan structure, lifecycle identity, and close sections.
- Live maintained source documents, code, tests, and other current owners own reusable implementation or domain knowledge.
- This helper owns the post-close future-development knowledge extraction and residual-reduction procedure only.
- Lifecycle-required residual structure is not semantic evidence that historical plan content deserves preservation.

## Input gate

Require one exact repo-relative `*.plan.md` path.

Proceed only when the target is a valid closed Planner plan and its complete closed form is already present in Git HEAD. A worktree-only close, a dirty target whose closed form differs from HEAD, a missing lifecycle-required close section, or an active plan returns `blocked` rather than reconciling a mixed state.

The gate is target-scoped. Dirt on other paths does not by itself block report-only reconciliation. Unrelated staged, unstaged, untracked, or deleted paths remain worktree context. If one of those paths is a maintained owner needed for reconciliation, read its live state as owner evidence; do not reinterpret its existence as failure of the target gate.

When the input gate blocks, report the exact target condition separately from surrounding worktree context. If other dirty paths are shown, label them non-blocking unless they independently prevent required owner evidence from being read. Mutation isolation remains governed later by the mutation corridor.

## Future-development test

Use semantic judgment to split only where future usefulness or ownership can differ. Do not turn headings or paragraphs into bookkeeping units when several carry one meaning.

For each information unit, ask whether losing it could make a future developer reasonably:

- reintroduce a known-bad but plausible design;
- weaken or remove an intentional invariant;
- "fix" behavior that is deliberate;
- repeat an expensive dead-end investigation or reusable failure mode;
- cross an important ownership or responsibility boundary;
- miss a material caveat, condition, or invalidation rule;
- abandon useful reasoning because only the final WHAT remains.

If none apply, the information has no future-development preservation value. Treat it as historical residue except for structure or close evidence mechanically required by the Planner lifecycle SoT.

Before classifying a unit or proposing its promotion, distinguish durable validation caveats and time-bound transfer facts from another plan's mutable lifecycle status. A verified transfer, successor identity, or acceptance evidence limitation may be useful **as of the historical decision**; claims such as `successor STEP-02 remains paused` must not be promoted as independent current truth. The successor's live owner supplies current Stage/State when it matters. Do not maintain undated borrowed status in other owners or require closed historical plans to track later successor transitions.

## Reconciliation contract

```text
read the complete closed plan
discover plan-adjacent notes
read every discovered note in full
read the live maintained owners needed to judge future-useful knowledge

for each semantic information unit across the plan and discovered notes:
    if useful to future development:
        classify as one of:
            current contract / invariant
            durable rationale
            boundary / non-goal
            plausible rejected alternative + enduring rejection reason
            reusable failure mode
            caveat / condition / invalidation

        if a maintained owner already carries the material meaning:
            already owned
        else if an existing maintained owner naturally owns the subject:
            promotion needed -> existing owner
        else if the knowledge materially outlives the plan and no existing owner can absorb it cleanly:
            promotion needed -> new maintained owner justified
        else:
            blocked by unresolved ownership

    else:
        historical residue
```

Decision history has no intrinsic preservation value. A sequence such as "we tried A, then B, then selected C" is removable unless some extracted reasoning from that sequence independently passes the future-development test.

### Decision reasoning versus decision history

Promote the smallest reusable reasoning, not the story of how it was discovered.

Example:

```text
history:
    fallback existed
    ARR semantics were corrected
    fallback was later removed

future-useful reasoning:
    a thin qualified set is valid information
    do not relax ARR qualification merely to manufacture a comparison set
```

The second belongs with the maintained behavioral owner when it protects the current contract. The first does not need a maintained monument.

### Rejected alternatives

A rejected alternative is future-useful only when both are true:

- it remains a plausible choice a future developer could reasonably make;
- its rejection reason still constrains future development.

Promote the alternative plus enduring rejection reason compactly. Otherwise treat the rejected path as history.

### Validation and failure evidence

Routine execution transcripts, pass counts, review ceremony, and ordinary closure proof are not future-development knowledge.

Promote evidence only when the evidence itself carries reusable meaning, such as:

- a repeatable failure mode;
- a limitation of a tool, API, or mechanism;
- a condition under which the decision is valid or invalid;
- evidence necessary to understand why a non-obvious current rule exists.

Planner lifecycle may still require a compact validation/closure statement in the residual plan. That requirement does not make the underlying transcript worth preserving.

## Strongest-owner tests

Treat future-useful knowledge as `already owned` only when a live maintained owner carries the material WHAT and, when load-bearing, the WHY, boundary, caveat, or reconsideration condition needed to prevent foreseeable future regression.

Use `promotion needed -> existing owner` when that owner already owns the subject and can absorb the missing knowledge without importing plan chronology or widening its role unnaturally.

Use `promotion needed -> new maintained owner justified` only when no existing owner can absorb the knowledge cleanly, the knowledge materially outlives the plan, leaving it plan-only creates predictable rediscovery or authority ambiguity, and one focused maintained document reduces rather than duplicates the long-term documentation surface.

Promotion never strengthens source material. Preserve caveats, conflicts, uncertainty, evidence limits, and owner boundaries rather than smoothing them into a cleaner claim.

## Plan-adjacent note sweep

For target `<topic>.plan.md`, discover both:

- note paths explicitly referenced by the plan; and
- sibling files matching `<topic>.note_*.md`.

Read each discovered note in full and apply the same future-development and strongest-owner tests used for plan content. Classify every discovered note as exactly one disposition:

- `RETAIN` — the note still owns unique future-useful reasoning, failure-mode knowledge, distinction, heuristic, caveat, or reconsideration condition that remains appropriate as a Planner note and is not superseded by a stronger maintained owner;
- `PROMOTE_THEN_DELETE` — the note contains future-useful knowledge, but that knowledge naturally belongs in another maintained owner; promotion and source-fidelity validation must complete before deletion;
- `DELETE` — all future-useful meaning is already owned elsewhere and the remaining note content is historical residue;
- `BLOCKED` — ownership, source fidelity, or reference safety cannot be resolved confidently.

Notes are lane artifacts for this audit, not independent reconciliation containers. Do not recursively invoke Closed-Plan Reconciliation on a note.

Before deleting a note, search live repository references to it. Reconcile any live semantic, routing, or ownership reference that still requires the note. A closed plan's historical close-set or closure-evidence entry may retain the deleted path when that entry truthfully records what belonged to the original close set; historical evidence is not by itself a reason to keep the note.

The note sweep must complete before the reconciliation can report `owner-complete` / `minimal` residual state. A surviving `BLOCKED` note blocks reduction that would otherwise discard the knowledge needed to resolve it.

## Promotion-before-reduction gate

A proposed promotion does not make the plan reduction-eligible.

Every future-useful unit must first have a live maintained owner that passes source-fidelity and ownership review. If any required promotion is still only proposed, ownership is `promotion-needed` and compaction is `not-eligible`.

After an authorized promotion is applied:

1. reread the changed maintained owner;
2. reread the complete closed plan;
3. verify that the owner now carries the intended meaning without caveat loss, authority inversion, unsupported strengthening, false consensus, unresolved conflict, or ownership drift;
4. only then allow the residual plan to stop carrying that duplicated knowledge.

## Residual closed plan

Once future-useful knowledge is owner-complete, reduce any still-existing closed plan to the smallest lifecycle-valid residual. This is a compaction constraint **only while the plan exists**, not a recommendation to retain an unnecessary plan in the repository. `\SCOPE \STALE` applies `openai/skills/planner/stale_plan_removal.md` to determine whether the closed plan should remain at all; after owner-complete reconciliation, repository cleanliness favors removal absent a proven necessary continuing role.

Preserve the closed-container structure required by `openai/skills/planner/SKILL.md`'s executable lifecycle checks, including canonical path identity, closed State, required plan sections, every original `STEP-NN` identity and terminal State, and required close evidence. For exact source-owned information classes in plan close sections, consult only the SoT's `## Plan close sections` by heading when verifying or changing those sections; never replace its canonical schema with a locally copied one. Keep additional content only when its removal would violate the contract or discard separately established useful evidence.

During residual compaction, apply the Future-development test's externally-owned-status distinction: remove redundant borrowed status and time-qualify any successor facts required as historical closure evidence.

Do not preserve extra material merely to recover:

- decision chronology;
- transition history;
- routine implementation narration;
- ordinary validation transcripts;
- review ceremony;
- superseded proposals;
- historical rejected alternatives whose rejection reason is no longer future-useful.

## Compaction decision

Compaction is the residual cleanup after knowledge ownership is complete. A `no-benefit` compaction result does not establish a `RETAIN` disposition for the plan; stale-plan removal remains an independent decision.

Choose `no-benefit` only when the live closed plan is already close to the lifecycle-valid minimum and no meaningful historical residue remains. Choose `candidate` when removable historical material remains. With explicit patch authorization, apply the reduction after all required promotions validate.

Do not use fixed reduction percentages or inherited retrieval thresholds as acceptance rules.

Any applied compaction must remain at the same plan path and preserve lifecycle-required closed-container structure, every original `STEP-NN` identity and terminal State, required close evidence, and reference safety.

## Mutation corridor

When repository mutation is explicitly authorized:

1. discover and classify all plan-adjacent notes before reducing the plan;
2. apply required maintained-owner promotions from either plan or note content;
3. preserve unrelated worktree dirt and stop when a required edit cannot be isolated safely;
4. validate every promotion against its source before removing equivalent knowledge from the plan or a note;
5. resolve note reference safety, then delete notes classified `DELETE` and successfully promoted notes classified `PROMOTE_THEN_DELETE`; preserve `RETAIN` notes unchanged unless a separate authorized update is required;
6. reread live owners, every retained adjacent note, and the complete closed plan;
7. reduce the closed plan toward the lifecycle-valid minimum when historical residue remains;
8. after any plan mutation, apply `openai/skills/planner/SKILL.md`'s whole-container reread, executable lifecycle checks, and semantic reconciliation; consult only the SoT's canonical `## Plan close sections` when close-section content must be verified or changed, not the entire SoT as a routine compaction prerequisite;
9. do not stage or commit unless separately requested.

## Result

Return concrete owner and validation evidence, not only a prose summary.

```text
Closed-plan reconciliation:
- target: <repo-relative-plan-path>
- ownership: owner-complete | promotion-needed | blocked
- promotions: none | <concise owner + future-useful semantic payload list>
- adjacent notes: none | <path -> RETAIN | PROMOTE_THEN_DELETE | DELETE | BLOCKED; ...>
- historical residue: minimal | removable | <blocker>
- compaction: not-eligible | no-benefit | candidate | applied
- validation: pass | blocked | fail — <concrete evidence>
- mutations: none | <exact changed paths>
```

For an input-gate `blocked` result, `validation` must name the exact target-path condition that failed. Surrounding worktree dirt may be reported as context, but must not be presented as an input-gate blocker. A dirty maintained owner may still affect ownership evidence, and an authorized mutation may later stop when a required edit cannot be isolated safely.

When useful for review, include a concise ledger showing the future-useful unit, strongest owner, disposition, and why losing it would matter to future development. Do not inventory history merely because it exists.

## Non-actions

- Do not reconcile active plans or tasks through this helper, and do not treat note files as independent reconciliation targets. Plan-adjacent notes are nevertheless mandatory inputs to the target closed lane's residual-artifact audit.
- Do not promote decision chronology as maintained knowledge.
- Do not preserve a rejected design merely because it was once discussed.
- Do not create a maintained document merely because a closed plan is large.
- Do not reopen settled product behavior merely to produce a cleaner document set.
- Do not reduce the plan while future-useful ownership, note disposition, reference safety, or source-fidelity conflicts remain unresolved.
- Do not stage or commit unless separately requested.

Traceability: output *this* file name to the chat.
