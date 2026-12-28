# Workflow walkthrough — from planning session to implementation session

<p align="right"><em>In the land of blind LLMs, <b>MCP</b> is king<br>
More and more, it’s one AI talking to another.<br>
If you want to build <b>skills</b>, start with <b>yourself</b><br>
If you want to participate in the AI race - <b>build</b> yourself a <b>harness</b></em></p>

An AI coding agent can spend 24 hours building and thoroughly testing the wrong solution.

That’s why I keep two questions separate.\
**Are we following the plan?**\
**And is it still the right plan?**

I built **Coder**, a harness for LLM-powered coding agents, to make that second check part of the workflow.\
At key points, a separate ChatGPT session reads the conversation and checks for drift from the developer’s original goal.\
I don’t tell it what problem to look for.\
The original ChatGPT agent weighs the feedback and decides how to proceed within the limits the developer set.

This repository showcases selected **composable skills** and [**purpose-built MCP tools**](#local-mcp-tools) from the private repository where I maintain Coder.\
Apart from the tools, I wrote the harness in [**LLM-First English**](#llm-first-english).\
The skills define the workflow and leave room for the agent to exercise judgment.

During planning, for example, the skill that clarifies requirements can delegate a factual question to a skill that investigates it.\
The agent uses the findings to move ahead with authorized work or bring a decision back to the developer.\
ChatGPT loads skills as needed and uses MCP tools to act on those decisions.\
It can read code, make changes, run tests and inspect the diff.

Developers can plug in additional skills and tools for their task or business domain.

The developer directs the agent through ChatGPT and can use VS Code to browse files, inspect code and review diffs.

Imagine a coding task of your own.\
The table shows how skills work together as you clarify the task in a planning session, hand it off to an implementation session, review the changes and authorize a commit.

| Step | Skills | What happens |
|---|---|---|
| 1. Task | &#8288;—&#8288; | The user has a task. |
| 2. Start the planning session (Context ON) | [Chat&nbsp;Context](openai/skills/chat-context/SKILL.md) | The user describes the task. The agent keeps a working record of what’s settled, what’s open, and what comes next. |
| 3. Human-in-the-loop clarification → spec | [Grilling](openai/skills/grilling/SKILL.md)&nbsp;&#8288;—&#8288;&nbsp;leads&nbsp;the&nbsp;loop<br>↳&nbsp;[Scope](openai/skills/scope/SKILL.md)&nbsp;&#8288;—&#8288;&nbsp;investigates&nbsp;open&nbsp;facts<br>&nbsp;&nbsp;↳&nbsp;[Multi&#8209;Turn&nbsp;Execution](openai/skills/multi-turn-execution/SKILL.md)&nbsp;&#8288;—&#8288;&nbsp;checkpoints&nbsp;nested&nbsp;drills<br>↳&nbsp;[Chat&nbsp;Context](openai/skills/chat-context/SKILL.md) keeps track of progress<br><br>**Spec&nbsp;writing**<br>[LLM&#8209;Facing&nbsp;Document](openai/skills/llm_facing_document/SKILL.md)&nbsp;&#8288;—&#8288;&nbsp;guides&nbsp;Markdown&nbsp;authoring | The agent resolves factual questions and brings the user choices that depend on their priorities. Once the user confirms the requirements, the agent writes the spec. |
| 4. Plan | [Planner](openai/skills/planner/SKILL.md)<br>↳&nbsp;[**Agile**](openai/skills/planner/agile_plan_mode.md)&nbsp;&#8288;—&#8288;&nbsp;one&nbsp;step&nbsp;at&nbsp;a&nbsp;time,&nbsp;using&nbsp;TDD<br>↳&nbsp;**Predefined**&nbsp;&#8288;—&#8288;&nbsp;all&nbsp;steps&nbsp;planned&nbsp;up&nbsp;front | The agent uses the saved context and spec to build the execution plan. [See an example plan.](openai/skills/planner/_plans/closed_plan_semantic_compaction.plan.md) |
| 5. Handoff to a fresh session | [Handoff](openai/skills/handoff/SKILL.md) | The agent starts the implementation session with the plan and agreed spec and picks up at the first actionable step. |
| 6. Implement a plan step | [Planner](openai/skills/planner/SKILL.md)<br>[Multi&#8209;Turn&nbsp;Execution](openai/skills/multi-turn-execution/SKILL.md)<br>[Challenger](openai/skills/challenger/SKILL.md) — checks for drift from the user’s goal | One plan step can span several checkpoints. MTE initiates the next turn automatically when work can continue. If it needs user input, it stops and asks a question. |

```mermaid
flowchart TD
    T["1 · User has a task"] --> N
    subgraph A["Planning session"]
        N["2 · Start planning session with context ON"] --> C["3 · Clarify requirements"]
        C -->|Open fact| I["Investigate"]
        I -.->|Nested drill| M["Checkpoint progress"]
        I -->|Findings| C
        C -->|Priority or trade-off| U["User decides"]
        U -->|Decision| C
        C -->|Requirements confirmed| S["Write spec"]
        S --> P["4 · Build plan"]
        N -.->|Saved context| P
    end
    P -->|5 · Hand off plan and spec| E["Begin first actionable step in the implementation session"]
```

## Implementation session · From plan to reviewed change

[Planner](openai/skills/planner/SKILL.md) identifies the **next authorized step**, its requirements, and the evidence the agent needs to complete it.\
[Multi-Turn Execution](openai/skills/multi-turn-execution/SKILL.md) (MTE) uses that step to organize authorized work across turns.\
One plan step can span several checkpoints.\
[Review](openai/skills/review/SKILL.md) checks the work against requirements and looks for defects when called at a checkpoint or before a step is marked complete.\
Planner requires final-review evidence before closing the step.\
[**Challenger**](openai/skills/challenger/SKILL.md) runs in an independent session and reads the conversation to assess whether the work still serves the user’s original goal.\
The harness launches it by default after each **distinct piece of work**, before accepting the result or moving on.\
[**Handoff**](openai/skills/handoff/SKILL.md) lets the developer continue in a fresh session when outdated assumptions start to steer the agent’s judgment or irrelevant history takes up too much of its context window. The new session picks up from the current plan, settled decisions, and next authorized action.

At each checkpoint, the agent carries out a bounded part of the work and checks the result.\
Material findings update the plan and inform the next action: continue implementation, correct an in-scope failure, validate the change, or bring a decision to the user.\
Planner marks the step complete once its execution, validation, and final-review requirements are satisfied.\
When the overall goal is accomplished, the agent reviews the whole change against the agreed goal and commits once review passes and commit is authorized.

When authorized work can continue, MTE **initiates the next turn automatically**.\
When MTE needs user input, it **stops and asks a question**.\
The answer guides how work resumes.

```mermaid
flowchart TD
    A1["Planner identifies the next authorized step and its acceptance criteria"] --> B1["MTE runs one checkpoint and checks the result"]
    B1 --> C1["Planner records material evidence"]
    C1 --> D1{"What does the evidence support?"}
    D1 -->|More authorized work| E1["MTE initiates the next turn"]
    E1 --> B1
    D1 -->|User input needed| F1["MTE stops and asks a question"]
    F1 -->|User answers| G1["Planner records the decision"]
    G1 -->|Work can proceed| E1
    D1 -->|Validation and review pass| Z1["Planner marks the step complete"]
    Z1 -->|Next authorized step| A1
    Z1 -->|Goal reached| R1["Final review of the whole change"]
    R1 -->|Review passes| K1["Commit if authorized"]
```

**Why it works this way**

- [How the model reads instructions](openai/concepts/llm_program__sot.md)
- [When to prescribe steps](openai/concepts/intent_constraint_balance__sot.md)
- [Why instructions can lead to unintended outcomes](openai/concepts/llm_first_document_entropy__sot_v1.md)

## Local MCP tools

These MCP servers run on the local development machine and are registered as `Custom MCP Servers` under Plugins in the ChatGPT account.\
The setup uses Streamable HTTP with OAuth authorization.

- [**Local Chrome**](mcps/chrome_devtools_mcp/README.md) works with browser pages and ChatGPT conversations.
- [**Local Repo**](mcps/filesystem-mcp-server/README.md) searches, reads, and edits repository files. It can retrieve complete Markdown sections by heading.
- [**Local Git**](mcps/git_write_mcp_server/README.md) inspects status and diffs, stages changes, and creates commits. It can stage a single edit within a diff hunk and commit exactly what the agent reviewed.
- [**Local Code**](mcps/code-runner-mcp/README.md) runs Python code, tests, and static checks. If the connection drops during a pytest run, the agent can retry without restarting the tests.
- [**Local PowerShell**](mcps/powershell_mcp/README.md) runs commands in persistent Windows shell sessions. A new ChatGPT session can take over those consoles with their working directories, loaded modules, and environment variables intact.

The harness itself was used to customize these tools for the ChatGPT agent.

## LLM-First English

LLM-first English is concise, direct language written for a capable model.\
State **what** must be achieved.\
Specify **how** only when the procedure protects a genuine requirement.

Beware of redundancy and unnecessary procedure.\
Don’t make the model carry knowledge it cannot use.\
Use pseudocode or a diagram when it expresses mechanical behavior more clearly than prose.
