from __future__ import annotations

from pathlib import Path


CONTRACT = Path(__file__).resolve().parents[1] / "commit_transaction.md"


def procedure() -> str:
    return CONTRACT.read_text(encoding="utf-8").split("## Procedure", 1)[1]


def test_global_status_check_follows_verified_commit() -> None:
    text = procedure()
    assert text.index("verify the resulting commit and intended scope with Local Git") < text.index(
        "on success (verified commit and exact intended scope):"
    ) < text.index("Local_Git.git_status(repo_path=<repository root>, paths omitted)")


def test_remaining_staged_paths_trigger_counted_warning() -> None:
    text = procedure()
    assert "else if global_status.staged_path_count > 0:" in text
    assert (
        'prominently emit "⚠️ STAGING NOT EMPTY AFTER COMMIT — '
        '{staged_path_count} files still staged"'
    ) in text


def test_failed_global_status_cannot_be_reported_clean() -> None:
    text = procedure()
    assert "if global_status check fails or is unavailable:" in text
    assert "⚠️ POST-COMMIT STAGING UNKNOWN — global Git index status could not be verified" in text
    assert "do not report the index as clean" in text


def test_verified_zero_staged_paths_emit_no_warning() -> None:
    text = procedure()
    assert "else:\n            emit no post-commit staging warning" in text
