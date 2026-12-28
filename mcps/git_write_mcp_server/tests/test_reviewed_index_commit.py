# Preserving unstaged edits and rejecting a stale review.
# Inspection excerpt only. Surrounding code and dependencies omitted.

def test_fragment_stage_prepare_commit_preserves_neighboring_unstaged_chunks(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The actual fragment workflow should commit only reviewed staged content."""

    repo_root = _make_repo(tmp_path)
    monkeypatch.setenv("GIT_WRITE_MCP_REPO_ROOT", str(repo_root))
    target = repo_root / "sample.txt"
    target.write_text("ONE\nTWO\nthree\nFOUR\nfive\n", encoding="utf-8")

    discovery = server.list_unstaged_fragments(
        repo_path=str(repo_root),
        paths=["sample.txt"],
        context_lines=3,
    )
    selected_ids = [
        str(fragment["fragment_id"])
        for fragment in discovery["fragments"]
        if fragment["old_lines"][0]["text"].rstrip("\r") == "two"
    ]
    assert len(selected_ids) == 1
    server.stage_git_fragments(
        repo_path=str(repo_root),
        snapshot_token=discovery["snapshot_token"],
        fragment_ids=selected_ids,
        paths=discovery["paths"],
        context_lines=discovery["context_lines"],
    )

    cached_before = _git(repo_root, "diff", "--cached", "--", "sample.txt")
    unstaged_before = _git(repo_root, "diff", "--", "sample.txt")
    assert "+TWO" in cached_before
    assert "+ONE" not in cached_before
    assert "+FOUR" not in cached_before
    assert "+ONE" in unstaged_before
    assert "+FOUR" in unstaged_before

    prepared = server.prepare_staged_commit(repo_path=str(repo_root), paths=["sample.txt"])
    result = server.commit_staged_snapshot(
        repo_path=str(repo_root),
        snapshot_token=prepared["snapshot_token"],
        message="commit selected fragment",
    )

    assert result["verified"] is True
    assert result["committed_paths"] == ["sample.txt"]
    assert _git(repo_root, "show", "HEAD:sample.txt") == "one\nTWO\nthree\nfour\nfive\n"
    assert target.read_text(encoding="utf-8") == "ONE\nTWO\nthree\nFOUR\nfive\n"
    assert _git(repo_root, "diff", "--cached", "--name-only") == ""
    unstaged_after = _git(repo_root, "diff", "--", "sample.txt")
    assert "+ONE" in unstaged_after
    assert "+FOUR" in unstaged_after
    assert "+TWO" not in unstaged_after


def test_commit_staged_snapshot_rejects_index_drift_without_moving_head(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A changed index must make the reviewed token stale before ref mutation."""

    repo_root = _make_repo(tmp_path)
    monkeypatch.setenv("GIT_WRITE_MCP_REPO_ROOT", str(repo_root))
    prepared = _prepare_sample(repo_root)
    before_head = _head(repo_root)
    (repo_root / "sample.txt").write_text("one\nTWO AGAIN\nthree\nfour\nfive\n", encoding="utf-8")
    _git(repo_root, "add", "sample.txt")

    with pytest.raises(server.LocalToolError) as exc_info:
        server.commit_staged_snapshot(
            repo_path=str(repo_root),
            snapshot_token=prepared["snapshot_token"],
            message="must not commit stale index",
        )

    assert exc_info.value.code == "staged_commit_snapshot_stale"
    assert _head(repo_root) == before_head
    assert _git(repo_root, "diff", "--cached", "--name-only") == "sample.txt\n"
