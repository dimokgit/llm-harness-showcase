# Showcase excerpt from the original package; surrounding code omitted.

def _nearest_project_root(cwd: Path) -> Path | None:
    """Return the nearest ancestor containing a pyproject.toml file."""
    for candidate in (cwd, *cwd.parents):
        if (candidate / "pyproject.toml").exists():
            return candidate
    return None

def _project_virtual_env_path(project_root: Path | None) -> Path | None:
    """Return the project-local .venv path when present."""
    if project_root is None:
        return None
    candidate = (project_root / ".venv").resolve()
    return candidate if candidate.exists() and candidate.is_dir() else None

def _project_python_command(project_virtual_env: Path | None) -> Path | None:
    """Return the project-local Python executable when present."""
    if project_virtual_env is None:
        return None
    candidate = project_virtual_env / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
    return candidate if candidate.exists() else None

def _resolve_python_command(command: str) -> str:
    """Resolve an absolute Python command when possible while preserving launch aliases."""
    candidate = Path(command).expanduser()
    return str(candidate.resolve()) if candidate.is_absolute() else command

def _python_command_for_cwd(cwd: Path) -> str:
    """Return the effective Python command for one requested working directory."""
    project_root = _nearest_project_root(cwd)
    project_virtual_env = _project_virtual_env_path(project_root)
    project_python = _project_python_command(project_virtual_env)
    if project_python is not None:
        return str(project_python.resolve())
    return _resolve_python_command(repo_default_python_command())


# Looking up a completed pytest result before starting a new process.

_PYTEST_REPLAY_SECONDS = 60.0

# Unrelated tool definitions omitted.
def is_replay_eligible(result: object) -> TypeGuard[dict[str, object]]:
    """Tracking starts before launch. Only a runtime outcome can be replayed, including nonzero exits and timeouts."""
    return (
        isinstance(result, dict)
        and "execution_fingerprint" in result
        and result.get("started") is True
        and result.get("phase") == "runtime"
    )


async def _invoke_local_tool_call(
    tool_name: str,
    func: Callable[..., Awaitable[object]],
    args: tuple[object, ...],
    kwargs: dict[str, object],
) -> object:
    """Consult the scoped flight after binding, or use the legacy launch window."""
    if tool_name not in _DUPLICATE_SUPPRESSED_TOOL_NAMES:
        with _DUPLICATE_CALL_LOCK:
            _reset_duplicate_predecessor_locked()
        if tool_name != "run_pytest":
            return await func(*args, **kwargs)
        lookup = pytest_replay_lookup.get()
        if lookup is not None:
            hit = lookup(_tool_call_fingerprint(tool_name, func, args, kwargs))
            if hit is not None:
                return hit
        result = await func(*args, **kwargs)
        if not is_replay_eligible(result):
            return result
        window = _PYTEST_REPLAY_SECONDS if lookup is not None else 0.0
        return {
            **result,
            "execution_attempt": "fresh",
            "duplicate_execution_warning": None,
            "same_call_retry_after_seconds": window,
            "same_call_fresh_after": datetime.fromtimestamp(_duplicate_wall_time() + window)
            .astimezone()
            .isoformat(timespec="seconds"),
        }
    # Other tools use a separate retry path, omitted here.
