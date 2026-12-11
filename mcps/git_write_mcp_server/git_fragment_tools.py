def stage_git_fragments(
    *,
    snapshot_token: object,
    fragment_ids: object,
    repo_path: object | None = None,
    paths: object = None,
    context_lines: object = 3,
    dry_run: bool = False,
    config: GitFragmentToolsConfig,
    dependencies: GitFragmentToolsDependencies,
) -> dict[str, object]:
    """Stage exact current server-owned fragments as one checked index transaction."""

    repo_root = dependencies.resolve_requested_repo(repo_path)
    normalized_snapshot_token = _validate_fragment_snapshot_token(
        snapshot_token,
        dependencies=dependencies,
    )
    normalized_fragment_ids = _validate_selected_fragment_ids(
        fragment_ids,
        dependencies=dependencies,
    )
    normalized_paths = _validate_fragment_paths(repo_root, paths, dependencies=dependencies)
    normalized_context_lines = _validate_fragment_context_lines(context_lines, dependencies=dependencies)
    request_id = dependencies.new_request_id()
    started = time.perf_counter()
    telemetry_summary = {
        "request_id": request_id,
        "repo_path": str(repo_root),
        "dry_run": dry_run,
        "path_count": len(normalized_paths),
        "context_lines": normalized_context_lines,
        "selected_fragment_count": len(normalized_fragment_ids),
    }
    dependencies.telemetry_event("git_write.fragments.stage_start", **telemetry_summary)

    payload = list_unstaged_fragments(
        repo_path=repo_root,
        paths=normalized_paths,
        context_lines=normalized_context_lines,
        config=config,
        dependencies=dependencies,
    )
    _require_current_fragment_snapshot(
        payload,
        normalized_snapshot_token,
        repo_root=repo_root,
        dependencies=dependencies,
    )
    try:
        selected_patch: SelectedFragmentPatch = build_selected_fragment_patch(
            changes=payload["changes"],
            parent_hunks=payload["parent_hunks"],
            fragments=payload["fragments"],
            selected_fragment_ids=normalized_fragment_ids,
        )
    except GitFragmentError as exc:
        raise _fragment_domain_error(repo_root, exc, dependencies=dependencies) from exc

    patch = selected_patch.patch
    dependencies.validate_patch_bounds(patch)
    patch_bytes = len(patch.encode("utf-8"))
    low_context_hunks = _stage_patch_low_context_hunks(patch)
    apply_summary = {
        **telemetry_summary,
        "patch_bytes": patch_bytes,
        "patch_hunks": selected_patch.hunk_count,
        "affected_path_count": len(selected_patch.paths),
        "low_context_hunk_count": len(low_context_hunks),
    }
    try:
        check_result = dependencies.run_git_apply(
            repo_root,
            patch,
            check_only=True,
            cached=True,
            unidiff_zero=bool(low_context_hunks),
            tool_name="stage_git_fragments",
            dry_run=dry_run,
        )
        dependencies.raise_for_git_apply_failure(
            check_result,
            phase="--cached --check",
            repo_root=repo_root,
            patch_bytes=patch_bytes,
        )
        dependencies.telemetry_event("git_write.fragments.stage_check_ok", **apply_summary)

        verified_payload = list_unstaged_fragments(
            repo_path=repo_root,
            paths=normalized_paths,
            context_lines=normalized_context_lines,
            config=config,
            dependencies=dependencies,
        )
        _require_current_fragment_snapshot(
            verified_payload,
            normalized_snapshot_token,
            repo_root=repo_root,
            dependencies=dependencies,
        )
        if not dry_run:
            apply_result = dependencies.run_git_apply(
                repo_root,
                patch,
                check_only=False,
                cached=True,
                unidiff_zero=bool(low_context_hunks),
                tool_name="stage_git_fragments",
                dry_run=dry_run,
            )
            dependencies.raise_for_git_apply_failure(
                apply_result,
                phase="--cached",
                repo_root=repo_root,
                patch_bytes=patch_bytes,
            )
            dependencies.telemetry_event("git_write.fragments.stage_apply_ok", **apply_summary)
            try:
                staged_preview = _stage_git_fragments_preview(
                    repo_root,
                    list(selected_patch.paths),
                    config=config,
                    dependencies=dependencies,
                )
            except Exception as exc:
                staged_preview = _unavailable_staged_fragment_preview(
                    patch,
                    list(selected_patch.paths),
                    exc,
                    config=config,
                    dependencies=dependencies,
                )
                dependencies.telemetry_event(
                    "git_write.fragments.stage_preview_unavailable",
                    **apply_summary,
                    elapsed_ms=round((time.perf_counter() - started) * 1000, 1),
                    error_type=type(exc).__name__,
                    error=dependencies.compact_error_text(exc),
                )
        else:
            staged_preview = _projected_fragment_preview(
                patch,
                list(selected_patch.paths),
                config=config,
                dependencies=dependencies,
            )
    except Exception as exc:
        dependencies.telemetry_event(
            "git_write.fragments.stage_error",
            **apply_summary,
            elapsed_ms=round((time.perf_counter() - started) * 1000, 1),
            error_type=type(exc).__name__,
            error=dependencies.compact_error_text(exc),
        )
        raise

    staged_preview_available = bool(staged_preview.get("available", True))
    staged_preview_projected = bool(staged_preview.get("projected", False))
    staged_preview_complete = (
        staged_preview_available
        and not staged_preview_projected
        and not bool(staged_preview["truncated"])
    )
    result_status = "dry_run" if dry_run else "staged"
    if not dry_run and not staged_preview_available:
        result_status = "staged_preview_unavailable"
    result = {
        "ok": True,
        "status": result_status,
        "repo_path": str(repo_root),
        "dry_run": dry_run,
        "checked": True,
        "staged": not dry_run,
        "index_only": True,
        "snapshot_token": normalized_snapshot_token,
        "paths": normalized_paths,
        "context_lines": normalized_context_lines,
        "fragment_ids": list(selected_patch.fragment_ids),
        "selected_fragment_count": len(selected_patch.fragment_ids),
        "selected_fragments": list(selected_patch.selected_fragments),
        "files_changed": list(selected_patch.paths),
        "patch_bytes": patch_bytes,
        "patch_hunks": selected_patch.hunk_count,
        "low_context_hunk_count": len(low_context_hunks),
        "staged_preview": staged_preview,
        "staged_preview_chars": staged_preview["diff_chars"],
        "staged_preview_truncated": staged_preview["truncated"],
        "staged_preview_projected": staged_preview_projected,
        "staged_preview_available": staged_preview_available,
        "staged_preview_complete": staged_preview_complete,
        "staged_preview_error": staged_preview.get("error"),
    }
    dependencies.telemetry_event(
        "git_write.fragments.stage_done",
        **apply_summary,
        status=result_status,
        staged=not dry_run,
        staged_preview_chars=staged_preview["diff_chars"],
        staged_preview_truncated=staged_preview["truncated"],
        staged_preview_projected=staged_preview_projected,
        staged_preview_available=staged_preview_available,
        staged_preview_complete=staged_preview_complete,
        elapsed_ms=round((time.perf_counter() - started) * 1000, 1),
    )
    return result
