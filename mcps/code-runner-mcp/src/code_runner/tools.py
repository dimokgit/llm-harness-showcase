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
