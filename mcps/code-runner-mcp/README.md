# Local Code

Local Code runs Python scripts, modules, and tests. When the requested working directory belongs to a project with its own virtual environment, the runner uses that project's Python.

`run_pytest` runs the project's tests. `validate_python_files` checks Python files with parsing, compilation, Ruff, and mypy.

## Choosing the Python interpreter

The [interpreter selection code](src/code_runner/tools.py) walks up from the requested working directory to the nearest project with a pyproject.toml file. It uses the Python executable in that project’s .venv when available and otherwise resolves the repository default.

The [selection test](tests/test_tools.py) creates a nested project and substitutes a known executable for its environment. It checks which interpreter the runner selects.

The original test runs in the full package. These source excerpts are provided for inspection.
