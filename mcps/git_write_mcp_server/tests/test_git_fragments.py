def test_stage_git_fragments_stages_only_selected_same_hunk_replacement(tmp_path: Path) -> None:
    """Server-owned fragment selection should preserve neighboring unstaged replacements."""

    with _temporary_repo(tmp_path) as repo_root:
        target = repo_root / "sample.txt"
        target.write_text("one\ntwo\nthree\nfour\nfive\n", encoding="utf-8")
        _commit_all(repo_root, "initial")
        target.write_text("ONE\nTWO\nthree\nFOUR\nfive\n", encoding="utf-8")
        discovery = server.list_unstaged_fragments(
            repo_path=str(repo_root),
            paths=["sample.txt"],
        )
        selected_id = _fragment_id_for_old_text(discovery, "two")

        result = server.stage_git_fragments(
            snapshot_token=discovery["snapshot_token"],
            fragment_ids=[selected_id],
            repo_path=str(repo_root),
            paths=discovery["paths"],
            context_lines=discovery["context_lines"],
        )
        cached = _cached_diff(repo_root, "sample.txt")
        unstaged = _unstaged_diff(repo_root, "sample.txt")

    assert result["staged"] is True
    assert result["fragment_ids"] == [selected_id]
    assert result["staged_preview_projected"] is False
    assert "+TWO" in cached
    assert "+ONE" not in cached
    assert "+FOUR" not in cached
    assert "+ONE" in unstaged
    assert "+FOUR" in unstaged
    assert "+TWO" not in unstaged
    assert target.read_text(encoding="utf-8") == "ONE\nTWO\nthree\nFOUR\nfive\n"
