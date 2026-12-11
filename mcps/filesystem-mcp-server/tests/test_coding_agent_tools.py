# Showcase excerpt: selected functions from the Local Repo package. Other module contents omitted.

@pytest.mark.asyncio()
async def test_replace_texts_in_file_applies_multiple_anchored_edits_against_original_snapshot(
    configured_roots: dict[str, Path], tool_map: dict[str, object]
) -> None:
    """Anchored replacements validate all old text against the original file before one write."""

    target = configured_roots["default"] / "notes.txt"
    original = b"title\nalpha old\nbeta old\ntail\n"
    target.write_bytes(original)

    result = await tool_map["replace_texts_in_file"].fn(
        path="notes.txt",
        edits=[
            {"start_line": 2, "end_line": 2, "old_text": "alpha old\n", "new_text": "ALPHA\n"},
            {"start_line": 3, "end_line": 3, "old_text": "beta old\n", "new_text": "BETA\n"},
        ],
    )

    assert result["ok"] is True
    assert result["error"] == {}
    assert result["warnings"] == []
    assert result["meta"]["tool_name"] == "replace_texts_in_file"
    assert isinstance(result["meta"]["request_id"], str)
    data = result["data"]
    assert data["ok"] is True
    assert data["dry_run"] is False
    assert data["files_changed"] == 1
    assert data["replacement_edits"] == 2
    assert data["edit_results"] == [
        {"index": 1, "start_line": 2, "end_line": 2, "old_line_count": 1, "new_line_count": 1},
        {"index": 2, "start_line": 3, "end_line": 3, "old_line_count": 1, "new_line_count": 1},
    ]
    assert data["before_sha256"] == hashlib.sha256(original).hexdigest()
    assert data["after_sha256"] == hashlib.sha256(target.read_bytes()).hexdigest()
    assert data["sha256"] == data["after_sha256"]
    assert data["write_mode"] == "atomic_replace"
    assert target.read_bytes() == b"title\nALPHA\nBETA\ntail\n"

@pytest.mark.asyncio()
async def test_replace_texts_in_file_old_text_mismatch_fails_without_writing(
    configured_roots: dict[str, Path], tool_map: dict[str, object]
) -> None:
    """Line range and old_text both have to match before any write."""

    target = configured_roots["default"] / "notes.txt"
    original = "one\ntwo\n"
    target.write_bytes(original.encode("utf-8"))

    result = await tool_map["replace_texts_in_file"].fn(
        path="notes.txt",
        edits=[{"start_line": 2, "end_line": 2, "old_text": "wrong\n", "new_text": "TWO\n"}],
    )

    raw_dict = _assert_old_text_mismatch_raw_exception(result, tool_name="replace_texts_in_file")
    assert raw_dict["path"] == "notes.txt"
    assert raw_dict["edit_index"] == 1
    assert raw_dict["start_line"] == 2
    assert raw_dict["end_line"] == 2
    assert raw_dict["selected_line_range"] == {"start_line": 2, "end_line": 2}
    assert raw_dict["expected_old_text"] == "wrong"
    assert raw_dict["actual_selected_text"] == "two"
    assert raw_dict["expected_old_text_repr"] == repr("wrong\n")
    assert raw_dict["actual_selected_text_repr"] == repr("two\n")
    assert raw_dict["expected_old_text_sha256"] == hashlib.sha256(b"wrong\n").hexdigest()
    assert raw_dict["actual_selected_text_sha256"] == hashlib.sha256(b"two\n").hexdigest()
    assert raw_dict["expected_old_text_characters"] == len("wrong\n")
    assert raw_dict["actual_selected_text_characters"] == len("two\n")
    assert raw_dict["expected_old_text_line_count"] == 1
    assert raw_dict["actual_selected_text_line_count"] == 1
    assert raw_dict["expected_old_text_truncated"] is False
    assert raw_dict["actual_selected_text_truncated"] is False
    assert raw_dict["max_returned_text_characters"] == 8000
    assert raw_dict["line_endings"] == "lf"
    assert raw_dict["final_newline"] is True
    assert target.read_text(encoding="utf-8") == original
