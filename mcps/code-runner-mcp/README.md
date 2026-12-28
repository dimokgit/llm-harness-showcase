# Local Code

> **For inspection only.** These code and test excerpts are incomplete and cannot run on their own.

The agent chooses which tests to run.\
Local Code runs them against the developer’s working copy, including uncommitted changes, and returns the results to ChatGPT.

## Selected tools

| Tool | Description |
|---|---|
| `inspect_python_modules` | Show where the project’s Python resolves each module and which classes, functions and exceptions the module exposes. |
| `run_uv` | Resolve the target environment before running `uv pip` package operations and reject ambiguous targets. |
| `run_python_source` | Run Python supplied by the agent in the project’s environment without creating a script file. |
| `run_pytest` | Let an identical retry in the same session join an active run or recover its result for up to 60 seconds after completion. |
| `validate_python_files` | Run five static checks and report `incomplete` if a check can’t finish or the target files or checker settings change. |

The five static checks cover parsing, compilation, Ruff linting, Ruff formatting and mypy type checking.

## Recovering a pytest result

If the connection drops during a test run, the agent can retry with the same arguments.\
The result identifies whether the request started a new run (`fresh`), joined the active run (`joined`), or retrieved a previous result (`replayed`).

The [server](src/code_runner/server.py#L111) lets an identical retry in the same session join the active run.\
After completion, the [tool wrapper](src/code_runner/tools.py#L54) checks for a retained result before starting pytest again.\
The [retry test](tests/test_pytest_replay.py#L4) cancels the original request, rejoins the run and retrieves the same failure and output from a single pytest process.

## Choosing the Python interpreter

The [interpreter selection code](src/code_runner/tools.py) walks up from the requested working directory to the nearest project with a pyproject.toml file. It uses the Python executable in that project’s .venv when available and otherwise resolves the repository default.

The [selection test](tests/test_tools.py) creates a nested project and substitutes a known executable for its environment. It checks which interpreter the runner selects.
