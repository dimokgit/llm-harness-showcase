# Local PowerShell

> **For inspection only.** These code and test excerpts are incomplete and cannot run on their own.

I extended PowerShell.MCP so the agent can use separate consoles for different tasks.\
When you move to a fresh ChatGPT session, the new session can take over those consoles with their working directories, loaded modules and environment variables intact.

`execute_command` can select a named console for a task. `wait_for_completion` and `cancel` target the same console when a command is still running.

## Selected tools

| Tool | Description |
|---|---|
| `get_sub_agents` | Return the current chat’s session ID and the names and IDs of its PowerShell subagents. |
| `accept_sub_agents` | Transfer ownership of all PowerShell subagents to the receiving chat without restarting their consoles. |
| `dispose_subagent` | Close the consoles for one named task or the entire chat and report any unconfirmed closures. |

## Keeping named and default consoles independent

The [session adapter](session_adapter.py) looks up a console by conversation and purpose. A command for an existing purpose goes back to the corresponding console.

The [routing test](tests/test_named_subagents.py) checks that commands sent to the `tests` console leave the default console’s state unchanged.

## Transferring consoles to a new chat

The [handoff code](session_adapter.py#L130) transfers all consoles together once they are idle and the receiving chat has none.\
The [handoff test](tests/test_named_subagents.py#L28) uses a simulated PowerShell backend to check that the new chat keeps both console IDs and their state, and the original chat loses access.
