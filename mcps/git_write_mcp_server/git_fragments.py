def build_hunk_and_fragment_records(
    files: Sequence[ParsedFileDiff],
    *,
    config: FragmentDiscoveryConfig,
) -> tuple[tuple[dict[str, object], ...], tuple[dict[str, object], ...]]:
    """Build canonical parent-hunk and selectable-fragment records."""

    parent_hunks: list[dict[str, object]] = []
    fragments: list[dict[str, object]] = []
    for file_diff in files:
        for hunk in file_diff.hunks:
            if len(parent_hunks) >= config.max_parent_hunks:
                raise _error(
                    "git_fragments_hunk_limit_exceeded",
                    "Fragment discovery exceeds the parent-hunk limit",
                    max_parent_hunks=config.max_parent_hunks,
                    suggested_next_step="Retry with narrower paths.",
                )
            parent_identity = {
                "path": hunk.path,
                "old_start": hunk.old_start,
                "old_count": hunk.old_count,
                "new_start": hunk.new_start,
                "new_count": hunk.new_count,
                "section": hunk.section,
                "body_lines": list(hunk.body_lines),
            }
            parent_hunk_id = _sha256_json(parent_identity)
            parent_hunks.append(
                {
                    "parent_hunk_id": parent_hunk_id,
                    **parent_identity,
                }
            )

            old_line = hunk.old_start
            new_line = hunk.new_start
            line_index = 0
            ordinal = 0
            while line_index < len(hunk.lines):
                line = hunk.lines[line_index]
                if line.kind == "context":
                    old_line += 1
                    new_line += 1
                    line_index += 1
                    continue

                run_old_start = old_line
                run_new_start = new_line
                deletions: list[HunkLine] = []
                additions: list[HunkLine] = []
                while (
                    line_index < len(hunk.lines)
                    and hunk.lines[line_index].kind != "context"
                ):
                    edit_line = hunk.lines[line_index]
                    if edit_line.kind == "deletion":
                        deletions.append(edit_line)
                        old_line += 1
                    else:
                        additions.append(edit_line)
                        new_line += 1
                    line_index += 1

                run_fragments: list[dict[str, object]] = []
                if deletions and additions and len(deletions) == len(additions):
                    for pair_index, (old_value, new_value) in enumerate(
                        zip(deletions, additions, strict=True)
                    ):
                        run_fragments.append(
                            _fragment_payload(
                                parent_hunk_id=parent_hunk_id,
                                path=hunk.path,
                                ordinal=ordinal,
                                kind="replacement",
                                old_start=run_old_start + pair_index,
                                new_start=run_new_start + pair_index,
                                old_lines=[old_value],
                                new_lines=[new_value],
                                splittable=True,
                            )
                        )
                        ordinal += 1
                else:
                    if deletions and additions:
                        kind: FragmentKind = "replacement"
                    elif deletions:
                        kind = "deletion"
                    else:
                        kind = "addition"
                    run_fragments.append(
                        _fragment_payload(
                            parent_hunk_id=parent_hunk_id,
                            path=hunk.path,
                            ordinal=ordinal,
                            kind=kind,
                            old_start=run_old_start,
                            new_start=run_new_start,
                            old_lines=deletions,
                            new_lines=additions,
                            splittable=False,
                        )
                    )
                    ordinal += 1

                if len(fragments) + len(run_fragments) > config.max_fragments:
                    raise _error(
                        "git_fragments_fragment_limit_exceeded",
                        "Fragment discovery exceeds the selectable-fragment limit",
                        max_fragments=config.max_fragments,
                        suggested_next_step="Retry with narrower paths.",
                    )
                fragments.extend(run_fragments)
    return tuple(parent_hunks), tuple(fragments)

def _selected_parent_hunk_body(
    parent_hunk: Mapping[str, object],
    fragments: Sequence[Mapping[str, object]],
    selected_ids: set[str],
) -> tuple[list[str], int, int]:
    """Render one parent hunk with only selected server-owned edits enabled."""

    path = str(parent_hunk["path"])
    parent_hunk_id = str(parent_hunk["parent_hunk_id"])
    old_start = int(parent_hunk["old_start"])
    new_start = int(parent_hunk["new_start"])
    parsed_lines = _recorded_hunk_lines(parent_hunk.get("body_lines"), path=path)
    observed_old = sum(1 for line in parsed_lines if line.kind in {"context", "deletion"})
    observed_new = sum(1 for line in parsed_lines if line.kind in {"context", "addition"})
    if observed_old != int(parent_hunk["old_count"]) or observed_new != int(parent_hunk["new_count"]):
        raise _error(
            "git_fragments_internal_mismatch",
            "Canonical parent-hunk counts disagree with its body",
            path=path,
            parent_hunk_id=parent_hunk_id,
        )

    output: list[str] = []
    line_index = 0
    fragment_index = 0
    ordinal = 0
    old_line = old_start
    new_line = new_start
    while line_index < len(parsed_lines):
        line = parsed_lines[line_index]
        if line.kind == "context":
            _append_rendered_line(output, " ", line)
            old_line += 1
            new_line += 1
            line_index += 1
            continue

        run_old_start = old_line
        run_new_start = new_line
        deletions: list[HunkLine] = []
        additions: list[HunkLine] = []
        while line_index < len(parsed_lines) and parsed_lines[line_index].kind != "context":
            edit_line = parsed_lines[line_index]
            if edit_line.kind == "deletion":
                deletions.append(edit_line)
                old_line += 1
            else:
                additions.append(edit_line)
                new_line += 1
            line_index += 1

        if deletions and additions and len(deletions) == len(additions):
            for pair_index, (old_value, new_value) in enumerate(zip(deletions, additions, strict=True)):
                if fragment_index >= len(fragments):
                    raise _error(
                        "git_fragments_internal_mismatch",
                        "Canonical parent hunk is missing aligned replacement fragments",
                        path=path,
                        parent_hunk_id=parent_hunk_id,
                    )
                fragment = fragments[fragment_index]
                _assert_fragment_record(
                    fragment,
                    parent_hunk_id=parent_hunk_id,
                    ordinal=ordinal,
                    kind="replacement",
                    old_start=run_old_start + pair_index,
                    new_start=run_new_start + pair_index,
                    old_lines=[old_value],
                    new_lines=[new_value],
                    splittable=True,
                )
                if str(fragment["fragment_id"]) in selected_ids:
                    _append_rendered_line(output, "-", old_value)
                    _append_rendered_line(output, "+", new_value)
                else:
                    _append_rendered_line(output, " ", old_value)
                fragment_index += 1
                ordinal += 1
            continue

        if fragment_index >= len(fragments):
            raise _error(
                "git_fragments_internal_mismatch",
                "Canonical parent hunk is missing an unsplittable fragment",
                path=path,
                parent_hunk_id=parent_hunk_id,
            )
        fragment = fragments[fragment_index]
        if deletions and additions:
            kind: FragmentKind = "replacement"
        elif deletions:
            kind = "deletion"
        else:
            kind = "addition"
        _assert_fragment_record(
            fragment,
            parent_hunk_id=parent_hunk_id,
            ordinal=ordinal,
            kind=kind,
            old_start=run_old_start,
            new_start=run_new_start,
            old_lines=deletions,
            new_lines=additions,
            splittable=False,
        )
        if str(fragment["fragment_id"]) in selected_ids:
            for old_value in deletions:
                _append_rendered_line(output, "-", old_value)
            for new_value in additions:
                _append_rendered_line(output, "+", new_value)
        else:
            for old_value in deletions:
                _append_rendered_line(output, " ", old_value)
        fragment_index += 1
        ordinal += 1

    if fragment_index != len(fragments):
        raise _error(
            "git_fragments_internal_mismatch",
            "Canonical parent hunk has extra fragment records",
            path=path,
            parent_hunk_id=parent_hunk_id,
        )
    selected_old_count = sum(1 for line in output if line.startswith((" ", "-")))
    selected_new_count = sum(1 for line in output if line.startswith((" ", "+")))
    return output, selected_old_count, selected_new_count

def build_selected_fragment_patch(
    *,
    changes: Sequence[Mapping[str, object]],
    parent_hunks: Sequence[Mapping[str, object]],
    fragments: Sequence[Mapping[str, object]],
    selected_fragment_ids: Sequence[str],
) -> SelectedFragmentPatch:
    """Build the exact index patch represented by selected current fragment IDs."""

    selected_ids = set(selected_fragment_ids)
    if not selected_ids:
        raise _error(
            "git_fragments_selection_empty",
            "At least one current fragment ID must be selected",
        )
    fragment_by_id: dict[str, Mapping[str, object]] = {}
    for fragment in fragments:
        fragment_id = str(fragment.get("fragment_id", ""))
        if not fragment_id or fragment_id in fragment_by_id:
            raise _error(
                "git_fragments_internal_mismatch",
                "Canonical discovery contains missing or duplicate fragment IDs",
                fragment_id=fragment_id,
            )
        fragment_by_id[fragment_id] = fragment
    unknown_ids = sorted(selected_ids - set(fragment_by_id))
    if unknown_ids:
        raise _error(
            "git_fragments_selection_unknown",
            "Selected fragment IDs are absent from the current snapshot",
            retryable=True,
            suggested_next_step="Run fragment discovery again and select IDs from the current snapshot.",
            unknown_fragment_ids=unknown_ids,
        )

    changes_by_path = {str(change["path"]): change for change in changes}
    fragments_by_parent: dict[str, list[Mapping[str, object]]] = {}
    fragments_by_path: dict[str, list[Mapping[str, object]]] = {}
    for fragment in fragments:
        parent_hunk_id = str(fragment["parent_hunk_id"])
        path = str(fragment["path"])
        fragments_by_parent.setdefault(parent_hunk_id, []).append(fragment)
        fragments_by_path.setdefault(path, []).append(fragment)
    for grouped_fragments in fragments_by_parent.values():
        grouped_fragments.sort(key=lambda fragment: int(fragment["ordinal"]))

    selected_paths = sorted({str(fragment_by_id[fragment_id]["path"]) for fragment_id in selected_ids})
    for path in selected_paths:
        change = changes_by_path.get(path)
        if change is None:
            raise _error(
                "git_fragments_internal_mismatch",
                "Selected fragment path is absent from canonical change metadata",
                path=path,
            )
        status = str(change["status"])
        if status in {"A", "D"}:
            path_fragment_ids = {str(fragment["fragment_id"]) for fragment in fragments_by_path.get(path, [])}
            if not path_fragment_ids.issubset(selected_ids):
                raise _error(
                    "git_fragments_partial_file_unsupported",
                    "Added and deleted files must be selected as complete server-owned files",
                    path=path,
                    status=status,
                )

    parent_hunks_by_path: dict[str, list[Mapping[str, object]]] = {}
    for parent_hunk in parent_hunks:
        parent_hunks_by_path.setdefault(str(parent_hunk["path"]), []).append(parent_hunk)
    for grouped_hunks in parent_hunks_by_path.values():
        grouped_hunks.sort(key=lambda hunk: (int(hunk["old_start"]), int(hunk["new_start"])))

    patch_parts: list[str] = []
    hunk_count = 0
    for path in selected_paths:
        change = changes_by_path[path]
        status = str(change["status"])
        file_parts: list[str] = [f"diff --git a/{path} b/{path}\n"]
        if status == "A":
            file_parts.append(f"new file mode {change['new_mode']}\n")
            file_parts.extend(("--- /dev/null\n", f"+++ b/{path}\n"))
        elif status == "D":
            file_parts.append(f"deleted file mode {change['old_mode']}\n")
            file_parts.extend((f"--- a/{path}\n", "+++ /dev/null\n"))
        else:
            file_parts.extend((f"--- a/{path}\n", f"+++ b/{path}\n"))

        full_delta_before = 0
        selected_delta_before = 0
        file_hunk_count = 0
        for parent_hunk in parent_hunks_by_path.get(path, []):
            parent_hunk_id = str(parent_hunk["parent_hunk_id"])
            grouped_fragments = fragments_by_parent.get(parent_hunk_id, [])
            parent_selected = any(str(fragment["fragment_id"]) in selected_ids for fragment in grouped_fragments)
            full_delta = int(parent_hunk["new_count"]) - int(parent_hunk["old_count"])
            if parent_selected:
                body, old_count, new_count = _selected_parent_hunk_body(
                    parent_hunk,
                    grouped_fragments,
                    selected_ids,
                )
                if not any(line.startswith(("+", "-")) for line in body):
                    raise _error(
                        "git_fragments_internal_mismatch",
                        "Selected parent hunk produced no patch edits",
                        path=path,
                        parent_hunk_id=parent_hunk_id,
                    )
                old_start = int(parent_hunk["old_start"])
                new_start = int(parent_hunk["new_start"]) - full_delta_before + selected_delta_before
                section = str(parent_hunk.get("section", ""))
                file_parts.append(
                    f"@@ -{_format_hunk_range(old_start, old_count)} "
                    f"+{_format_hunk_range(new_start, new_count)} @@{section}\n"
                )
                file_parts.extend(body)
                selected_delta_before += new_count - old_count
                file_hunk_count += 1
                hunk_count += 1
            full_delta_before += full_delta
        if file_hunk_count == 0:
            raise _error(
                "git_fragments_internal_mismatch",
                "Selected fragment path produced no patch hunks",
                path=path,
            )
        patch_parts.extend(file_parts)

    selected_records = tuple(
        _selected_fragment_summary(fragment)
        for fragment in fragments
        if str(fragment["fragment_id"]) in selected_ids
    )
    return SelectedFragmentPatch(
        patch="".join(patch_parts),
        fragment_ids=tuple(str(fragment["fragment_id"]) for fragment in selected_records),
        paths=tuple(selected_paths),
        hunk_count=hunk_count,
        selected_fragments=selected_records,
    )
