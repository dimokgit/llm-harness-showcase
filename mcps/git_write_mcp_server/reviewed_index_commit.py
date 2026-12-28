# Binding the review to the staged tree and checking it before updating the ref.
# Inspection excerpt only. Surrounding code and dependencies omitted.

def _snapshot_token(snapshot_fields: dict[str, object]) -> str:
    """Return a deterministic token for one complete staged snapshot."""

    serialized = json.dumps(
        {"version": 1, **snapshot_fields},
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(serialized).hexdigest()


def _capture_snapshot(
    *,
    repo_root: Path,
    requested_paths: list[str] | None,
    config: ReviewedIndexCommitConfig,
    dependencies: ReviewedIndexCommitDependencies,
) -> StagedCommitSnapshot:
    """Capture and validate the complete staged-index state."""

    # Repository checks and collection of the staged diff omitted.
    staged_diff_sha256 = hashlib.sha256(staged_diff_bytes).hexdigest()
    snapshot_fields: dict[str, object] = {
        "repo_identity": str(repo_root),
        "head_ref": head_ref,
        "head_oid": head_oid,
        "index_entries_sha256": index_entries_sha256,
        "index_tree": index_tree,
        "staged_paths": list(staged_paths),
        "staged_diff_sha256": staged_diff_sha256,
    }
    return StagedCommitSnapshot(
        repo_identity=str(repo_root),
        head_ref=head_ref,
        head_oid=head_oid,
        index_entries_sha256=index_entries_sha256,
        index_tree=index_tree,
        staged_paths=staged_paths,
        staged_diff=staged_diff,
        staged_diff_sha256=staged_diff_sha256,
        snapshot_token=_snapshot_token(snapshot_fields),
    )


def prepare_staged_commit(
    *,
    repo_root: Path,
    paths: list[str],
    config: ReviewedIndexCommitConfig,
    dependencies: ReviewedIndexCommitDependencies,
) -> dict[str, object]:
    """Return one complete reviewable staged snapshot and its stateless token."""

    snapshot = _capture_snapshot(
        repo_root=repo_root,
        requested_paths=paths,
        config=config,
        dependencies=dependencies,
    )
    return {
        "ok": True,
        "status": "prepared",
        "repo_path": snapshot.repo_identity,
        "snapshot_token": snapshot.snapshot_token,
        "head_ref": snapshot.head_ref,
        "expected_head": snapshot.head_oid,
        "index_entries_sha256": snapshot.index_entries_sha256,
        "index_tree": snapshot.index_tree,
        "paths": list(snapshot.staged_paths),
        "path_count": len(snapshot.staged_paths),
        "staged_diff": snapshot.staged_diff,
        "staged_diff_sha256": snapshot.staged_diff_sha256,
        "staged_diff_bytes": len(snapshot.staged_diff.encode("utf-8")),
        "staged_diff_chars": len(snapshot.staged_diff),
        "staged_diff_lines": len(snapshot.staged_diff.splitlines()),
        "review_complete": True,
        "truncated": False,
    }


def _require_snapshot_token(
    snapshot: StagedCommitSnapshot,
    supplied_token: str,
    *,
    repo_root: Path,
    dependencies: ReviewedIndexCommitDependencies,
    phase: str,
) -> None:
    """Reject any staged state that differs from the reviewed snapshot."""

    if snapshot.snapshot_token == supplied_token:
        return
    raise dependencies.local_tool_error(
        "staged_commit_snapshot_stale",
        "reviewed staged-commit snapshot no longer matches HEAD, ref, index, paths, or staged diff",
        category="precondition_failed",
        retryable=False,
        suggested_next_step="Run prepare_staged_commit again, review the complete returned diff, and use only the new snapshot token.",
        repo_path=str(repo_root),
        phase=phase,
        supplied_snapshot_token=supplied_token,
        current_head=snapshot.head_oid,
        current_head_ref=snapshot.head_ref,
        current_index_entries_sha256=snapshot.index_entries_sha256,
        current_staged_paths=list(snapshot.staged_paths),
    )

# Parent and ref inspection helpers omitted.
def commit_staged_snapshot(
    *,
    repo_root: Path,
    snapshot_token: str,
    message: str,
    config: ReviewedIndexCommitConfig,
    dependencies: ReviewedIndexCommitDependencies,
) -> dict[str, object]:
    """Commit exactly one previously prepared complete staged snapshot."""

    prepared = _capture_snapshot(
        repo_root=repo_root,
        requested_paths=None,
        config=config,
        dependencies=dependencies,
    )
    _require_snapshot_token(
        prepared,
        snapshot_token,
        repo_root=repo_root,
        dependencies=dependencies,
        phase="pre_commit",
    )

    index_tree = _validate_oid(
        _git_output(
            repo_root,
            ["write-tree"],
            config=config,
            dependencies=dependencies,
            error_code="staged_commit_object_creation_failed",
            phase="create_index_tree",
        ).decode("ascii", errors="replace"),
        repo_root=repo_root,
        field="index tree",
        dependencies=dependencies,
    )
    if index_tree != prepared.index_tree:
        raise dependencies.local_tool_error(
            "staged_commit_index_tree_mismatch",
            "reviewed staged-commit write-tree result differs from the token-bound index tree",
            category="precondition_failed",
            retryable=False,
            suggested_next_step="Inspect live index state, prepare a new snapshot, and do not advance the ref from this token.",
            repo_path=str(repo_root),
            expected_index_tree=prepared.index_tree,
            actual_index_tree=index_tree,
            expected_index_entries_sha256=prepared.index_entries_sha256,
        )
    after_write_tree = _capture_snapshot(
        repo_root=repo_root,
        requested_paths=None,
        config=config,
        dependencies=dependencies,
    )
    _require_snapshot_token(
        after_write_tree,
        snapshot_token,
        repo_root=repo_root,
        dependencies=dependencies,
        phase="after_write_tree",
    )

    commit_args = ["commit-tree", index_tree]
    if prepared.head_oid is not None:
        commit_args.extend(["-p", prepared.head_oid])
    commit_args.extend(["-F", "-"])
    commit_sha = _validate_oid(
        _git_output(
            repo_root,
            commit_args,
            config=config,
            dependencies=dependencies,
            error_code="staged_commit_object_creation_failed",
            phase="create_commit_object",
            input_bytes=message.encode("utf-8"),
        ).decode("ascii", errors="replace"),
        repo_root=repo_root,
        field="created commit",
        dependencies=dependencies,
    )

    revalidated = _capture_snapshot(
        repo_root=repo_root,
        requested_paths=None,
        config=config,
        dependencies=dependencies,
    )
    _require_snapshot_token(
        revalidated,
        snapshot_token,
        repo_root=repo_root,
        dependencies=dependencies,
        phase="before_ref_update",
    )

    expected_old = prepared.head_oid or ("0" * len(index_tree))
    update_result = _run_git(
        repo_root,
        ["update-ref", prepared.head_ref, commit_sha, expected_old],
        config=config,
        dependencies=dependencies,
    )
    if update_result.returncode != 0:
        details = (update_result.stderr or update_result.stdout or b"").decode("utf-8", errors="replace").strip()
        raise dependencies.local_tool_error(
            "staged_commit_ref_update_failed",
            "reviewed staged-commit created an unreachable commit object but did not advance the target ref",
            category="precondition_failed",
            retryable=False,
            suggested_next_step="Inspect live HEAD and staged state, then prepare a new snapshot; do not retry the old token blindly.",
            repo_path=str(repo_root),
            head_ref=prepared.head_ref,
            expected_head=prepared.head_oid,
            commit_sha=commit_sha,
            commit_created=True,
            ref_updated=False,
            git_exit_code=update_result.returncode,
            git_message=details,
        )
    # Post-update verification and response omitted.
