---
title: Two-Chat Wake-Up Routing — AOS
pip_type: STANDARD
pip_scope: always_on
pip_priority: governing
standard_id: two_chat_wake_up_routing
version: v4
last_pip_update: 2026-11-23
activation: always_on
status: active
---

# Two-Chat Wake-Up Routing — AOS

## Rule

When delegating work to another ordinary ChatGPT chat:
    submit a self-contained user prompt to the chat selected by the user, or a new chat if none was selected
    include `caller_url: <this chat's exact URL>` and the task
    only if this chat's current task depends on the delegated result, request `Wake Up from <called chat URL>` to `caller_url` when finished
    end this turn after confirmed submission; do not poll
