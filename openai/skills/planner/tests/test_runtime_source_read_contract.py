"""Focused Planner runtime-source-read regression checks.

These inspect the maintained instructions. Behavioral acceptance also requires
contrasting model-execution fixtures; textual checks alone are not that proof.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest


PLANNER = Path(__file__).resolve().parents[1]
OPENAI = PLANNER.parents[1]
SOT = OPENAI / "concepts" / "planner_work_unit_lifecycle__sot.md"


def md(path: Path) -> str:
    return path.read_text(encoding="utf-8")


@pytest.mark.parametrize(
    "file_name",
    [
        "SKILL.md",
        "agile_plan_mode.md",
        "plan_step_gate.md",
        "dependency_reconciliation.md",
        "closed_plan_reconciliation.md",
    ],
)
def test_routine_planner_owner_does_not_require_full_sot_read(file_name: str) -> None:
    text = md(PLANNER / file_name)
    assert not re.search(
        r"(?i)\b(?:read|use|apply)\s+(?:the\s+)?(?:entire\s+|full\s+)?lifecycle SoT\b",
        text,
    ), file_name
    assert (
        "Read `openai/concepts/planner_work_unit_lifecycle__sot.md` before any plan/task mutation"
        not in text
    )


@pytest.mark.parametrize(
    "case,owner,operative_check",
    [
        (
            "valid one-work-units versus duplicate or missing section",
            "SKILL.md",
            "exactly one `## Work units`",
        ),
        (
            "valid stable step versus duplicate step identity",
            "SKILL.md",
            "unique stable local `### STEP-NN`",
        ),
        (
            "one active versus two active steps",
            "SKILL.md",
            "At most one step in each container is active",
        ),
        (
            "completed final-review versus early completion",
            "SKILL.md",
            "`completed` requires `Stage: final_review`",
        ),
        (
            "waiting edge versus waiting with no target",
            "SKILL.md",
            "if and only if `State: waiting`",
        ),
        (
            "completed/cancelled step versus terminal step retaining an edge",
            "SKILL.md",
            "`ready | next | active | paused | completed | cancelled` require `Depends on: none`",
        ),
        (
            "unresolved edge versus finalized exact edge",
            "dependency_reconciliation.md",
            "When the edge is unresolved",
        ),
        (
            "task stub versus duplicate substantive plan/task body",
            "SKILL.md",
            "own the substantive work",
        ),
        (
            "task identifies parent plan versus missing parent-plan reference",
            "SKILL.md",
            "The task must identify its parent plan",
        ),
        (
            "task states acceptance criteria versus absent criteria",
            "SKILL.md",
            "state acceptance criteria",
        ),
        (
            "active task versus incorrect close section",
            "SKILL.md",
            "`## Closure evidence` is absent while active",
        ),
        (
            "uncommitted closed versus HEAD-backed closure",
            "SKILL.md",
            "worktree-only closure is incomplete",
        ),
        (
            "unjustified release versus retained local pause",
            "dependency_reconciliation.md",
            "`waiting -> paused`",
        ),
    ],
)
def test_contrasting_scenarios_have_executable_discriminators(
    case: str, owner: str, operative_check: str
) -> None:
    assert operative_check in md(PLANNER / owner), case


def test_exact_close_schema_remains_source_owned_and_section_scoped() -> None:
    source = md(SOT)
    skill = md(PLANNER / "SKILL.md")
    close_gate = md(PLANNER / "close_gate.md")
    agile = md(PLANNER / "agile_plan_mode.md")

    assert "## Plan close sections" in source and "## Task close section" in source
    assert "they must not copy this schema" in source
    assert "read that named section on demand rather than copying its schema" in skill
    assert "consult **only** the canonical SoT section" in close_gate
    assert "consult only the SoT's `## Plan close sections` by heading" in agile
    assert "record:\n        closure reason" not in skill + close_gate + agile


def test_closed_plan_compaction_uses_runtime_checks_and_narrow_source() -> None:
    content = md(PLANNER / "closed_plan_reconciliation.md")
    assert "after any plan mutation, apply `openai/skills/planner/SKILL.md`" in content
    assert "consult only the SoT's canonical `## Plan close sections`" in content
    assert (
        "reconciliation through `openai/concepts/planner_work_unit_lifecycle__sot.md`"
        not in content
    )


def test_full_source_review_remains_available_outside_routine_execution() -> None:
    assert "Read the lifecycle SoT and the complete target container" in md(
        PLANNER / "container_conformance_review.md"
    )
    assert (
        "source-change owner must invoke existing Skill Maintenance and Review"
        in md(PLANNER / "SKILL.md")
    )


def test_optional_plan_hooks_have_one_owner_and_no_task_trigger() -> None:
    source = md(SOT)
    skill = md(PLANNER / "SKILL.md")
    assert "optional ## Hooks is an H2 sibling of ## Work units" in source
    assert "Plan-level `## Hooks` is an optional sibling H2" in skill
    assert "Task-only changes do not emit `plan.updated`" in skill
    assert "Hook labels identify actions, not executable commands" in skill


def test_hook_action_follows_reconciled_plan_without_full_sot_reload() -> None:
    skill = md(PLANNER / "SKILL.md")
    mutation = skill.split("After **each** Planner-owned plan/task mutation", 1)[1]
    mutation = mutation.split("A delegated gate applies these invariants", 1)[0]
    ordered = (
        "reread the complete affected container",
        "validate the lifecycle checks above",
        "if a plan changed and reconciled:",
        "run its matching plan.updated hook before accepting the state result",
    )
    positions = [mutation.index(item) for item in ordered]
    assert positions == sorted(positions)
    assert "under the existing mutation authorization" in mutation
    assert "not a routine full-file execution dependency" in skill
    assert "read that named section on demand" in skill
