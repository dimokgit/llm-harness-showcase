# Showcase excerpt: selected functions from the Local Repo package. Other module contents omitted.

def _resolve_line_range_text_replacement(
    *,
    path: str,
    index: int,
    start_line: int,
    end_line: int,
    original_lines: list[str],
    offsets: list[int],
    expected_old_text: str | None,
    new_text: str,
    replacement_delimiter: str,
    line_endings: str,
    final_newline: bool,
    use_anchor_mismatch_diagnostic: bool,
) -> _ResolvedTextReplacement:
    """Resolve one line-range replacement using line-body comparison and rendering semantics."""

    total_lines = len(original_lines)
    if start_line > total_lines:
        raise ValueError(f"start_line {start_line} is beyond end of file ({total_lines} lines) for edit {index}")
    if end_line > total_lines:
        raise ValueError(f"end_line {end_line} is beyond end of file ({total_lines} lines) for edit {index}")

    selected_lines = original_lines[start_line - 1 : end_line]
    selected_text = "".join(selected_lines)
    selected_range = _parse_selected_line_range_text(selected_lines)

    if expected_old_text is not None:
        expected_old_bodies = _parse_line_range_payload_text(expected_old_text)
        selected_line_count = end_line - start_line + 1
        old_text_line_count = len(expected_old_bodies)
        if old_text_line_count != selected_line_count:
            diagnostic = _old_text_line_count_mismatch_diagnostic(
                path=path,
                edit_index=index,
                start_line=start_line,
                end_line=end_line,
                selected_line_count=selected_line_count,
                old_text_line_count=old_text_line_count,
                line_endings=line_endings,
                final_newline=final_newline,
            )
            if use_anchor_mismatch_diagnostic:
                raise _OldTextLineCountMismatch(diagnostic)
            raise ValueError(
                f"old_text line-count mismatch for '{path}' lines {start_line}-{end_line}: "
                f"line range spans {selected_line_count} lines, "
                f"old_text describes {old_text_line_count} logical lines"
            )
        if selected_range.bodies != expected_old_bodies:
            rendered_expected_old_text = _render_line_range_text_with_delimiters(
                expected_old_bodies,
                selected_range.delimiters,
            )
            if use_anchor_mismatch_diagnostic:
                raise _AnchoredOldTextMismatch(
                    _anchored_old_text_mismatch_diagnostic(
                        path=path,
                        edit_index=index,
                        start_line=start_line,
                        end_line=end_line,
                        selected_text=selected_text,
                        rendered_old_text=rendered_expected_old_text,
                        line_endings=line_endings,
                        final_newline=final_newline,
                    )
                )
            raise ValueError(f"expected_old_text mismatch for '{path}' lines {start_line}-{end_line}")

    new_bodies = _parse_line_range_payload_text(new_text)
    return _ResolvedTextReplacement(
        index=index,
        start_line=start_line,
        end_line=end_line,
        start_index=offsets[start_line - 1],
        end_index=offsets[end_line],
        old_text=selected_text,
        rendered_new_text=_render_line_range_replacement_text(
            new_bodies,
            delimiter=replacement_delimiter,
            final_delimiter_present=bool(selected_range.delimiters and selected_range.delimiters[-1]),
        ),
    )

def _resolve_anchored_replacement_edits(
    path: str,
    original_lines: list[str],
    edits: list[_ReplaceTextsInFileEdit],
    *,
    line_endings: str,
    final_newline: bool,
) -> tuple[_ResolvedTextReplacement, ...]:
    """Resolve all anchored replacements against the original line snapshot."""
    offsets = _line_offsets(original_lines)
    replacement_delimiter = _line_range_replacement_delimiter(original_lines)
    resolved_edits: list[_ResolvedTextReplacement] = []

    for index, edit in enumerate(edits, start=1):
        resolved_edits.append(
            _resolve_line_range_text_replacement(
                path=path,
                index=index,
                start_line=edit.start_line,
                end_line=edit.end_line,
                original_lines=original_lines,
                offsets=offsets,
                expected_old_text=edit.old_text,
                new_text=edit.new_text,
                replacement_delimiter=replacement_delimiter,
                line_endings=line_endings,
                final_newline=final_newline,
                use_anchor_mismatch_diagnostic=True,
            )
        )

    sorted_edits = sorted(resolved_edits, key=lambda edit: (edit.start_index, edit.end_index))
    previous_edit: _ResolvedTextReplacement | None = None
    for edit in sorted_edits:
        if previous_edit is not None and edit.start_index < previous_edit.end_index:
            raise ValueError(
                f"Overlapping replacement spans for '{path}': edit {previous_edit.index} overlaps edit {edit.index}"
            )
        previous_edit = edit
    return tuple(sorted_edits)

def _apply_resolved_replacements(content: str, edits: tuple[_ResolvedTextReplacement, ...]) -> str:
    """Apply validated non-overlapping replacements to one original content snapshot."""
    parts: list[str] = []
    source_index = 0
    for edit in edits:
        parts.append(content[source_index : edit.start_index])
        parts.append(edit.rendered_new_text)
        source_index = edit.end_index
    parts.append(content[source_index:])
    return "".join(parts)

def _plan_replace_texts_in_file(
    path: str,
    edits: _ReplaceTextsInFileEdits,
    expected_sha256: str | None,
) -> _SingleFileReplacementPlan:
    """Build a validated single-file anchored replacement plan without writing."""
    validated_edits = _validate_replace_texts_in_file_edits(edits)
    validated_path = _validate_existing_file_path(path)
    content, before_sha256, line_endings, final_newline = _read_text_replacement_snapshot(
        validated_path,
        path,
    )
    if expected_sha256 and before_sha256.lower() != expected_sha256.lower():
        raise ValueError(
            f"Before-edit SHA-256 mismatch for '{path}': file changed since it was read; "
            f"expected_before_sha256 {expected_sha256}, actual_before_sha256 {before_sha256}"
        )

    original_lines = content.splitlines(keepends=True)
    resolved_edits = _resolve_anchored_replacement_edits(
        path,
        original_lines,
        validated_edits,
        line_endings=line_endings,
        final_newline=final_newline,
    )
    after_content = _apply_resolved_replacements(content, resolved_edits)
    return _SingleFileReplacementPlan(
        path=path,
        validated_path=validated_path,
        before_content=content,
        after_content=after_content,
        before_sha256=before_sha256,
        line_endings=line_endings,
        final_newline=final_newline,
        edits=resolved_edits,
    )
