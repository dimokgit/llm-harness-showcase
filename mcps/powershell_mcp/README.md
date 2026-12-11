# Local PowerShell

Local PowerShell lets the agent run commands in a persistent Windows PowerShell console. The ChatGPT adapter routes commands by conversation and purpose.

`execute_command` can select a named console for a task. `wait_for_completion` and `cancel` target the same console when a command is still running.

## Keeping named and default consoles independent

The [session adapter](session_adapter.py) looks up a console by conversation and purpose. A command for an existing purpose goes back to the corresponding console.

The [routing test](tests/test_named_subagents.py) runs three increments against a simulated PowerShell backend. Two go to the named tests console and one to the default console. The final counters are two and one, and only two consoles were allocated.

The original test runs in the full package. These source excerpts are provided for inspection.
