# Showcase excerpt from the original package; surrounding code omitted.

def test_python_command_for_cwd_prefers_nearest_project_python(
    configured_env: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Nearest project Python wins over the repo-default Python for a requested cwd."""
    project_root = configured_env / "nested_project"
    project_root.mkdir()
    project_venv, _ = _write_project_env(project_root)
    monkeypatch.setattr(tools, "repo_default_python_command", lambda: "missing-repo-default-python")
    monkeypatch.setattr(
        tools,
        "_project_python_command",
        lambda project_virtual_env: Path(sys.executable) if project_virtual_env == project_venv.resolve() else None,
    )

    assert tools._python_command_for_cwd(project_root) == sys.executable
