# Showcase excerpt from the original package; surrounding code omitted.

class NamedSessionRouter:

    @staticmethod
    def _purpose(arguments: dict[str, Any]) -> str:
        selected = arguments.get("subagent")
        if selected is None:
            return "default"
        if not isinstance(selected, str) or not selected.strip():
            raise AgentContinuationError(
                "subagent must be a non-empty purpose string or null."
            )
        return selected.strip()

    async def route(
        self,
        chat_identity: str,
        tool_name: str,
        arguments: dict[str, Any] | None,
    ) -> types.CallToolResult:
        """Select an existing purpose, or create it only for execute_command."""

        if tool_name not in {
            "execute_command",
            "get_current_location",
            "wait_for_completion",
            "cancel",
            "close_console",
        }:
            return _error_result(f"Unsupported named PowerShell tool: {tool_name!r}.")
        supplied = dict(arguments or {})
        purpose = self._purpose(supplied)
        key = (chat_identity, purpose)
        supplied.pop("subagent", None)
        for private in _ROUTING_ARGUMENTS:
            supplied.pop(private, None)

        async with self._lock:
            if chat_identity in self._disposing_chats:
                return _error_result("This chat has a disposal in progress.")
            record = self._by_chat.get(chat_identity, {}).get(purpose)
            agent_id = record.agent_id if record is not None else None
            if key in self._disposing:
                return _error_result(f"Subagent {purpose!r} is being disposed.")
            if agent_id is None and tool_name != "execute_command":
                return _error_result(
                    f"Unknown subagent {purpose!r} in this chat. "
                    "Use get_sub_agents() to inspect existing purposes."
                )
            if tool_name == "execute_command":
                if key in self._busy:
                    return _error_result(
                        f"Subagent {purpose!r} already has a command in flight "
                        "or awaiting completion. Use wait_for_completion or cancel."
                    )
                self._busy.add(key)
            self._active_by_chat[chat_identity] = (
                self._active_by_chat.get(chat_identity, 0) + 1
            )
            self._active_by_purpose[key] = self._active_by_purpose.get(key, 0) + 1

        result: types.CallToolResult | None = None
        try:
            if agent_id is None:
                first_args = {**supplied, "is_subagent": True}
                first = await self._upstream.call_tool("execute_command", first_args)
                agent_id = extract_agent_id(first)
                async with self._lock:
                    self._by_chat.setdefault(chat_identity, {})[purpose] = (
                        SubagentState(
                            agent_id, _reported_console_pids(first, "execute_command")
                        )
                    )
                if self._explicit_nonexecution(first):
                    result = await self._upstream.call_tool(
                        "execute_command", {**supplied, "agent_id": agent_id}
                    )
                else:
                    result = first
            else:
                result = await self._upstream.call_tool(
                    tool_name, {**supplied, "agent_id": agent_id}
                )
                if tool_name == "execute_command" and self._respawn_nonexecution(
                    result
                ):
                    async with self._lock:
                        self._by_chat[chat_identity][purpose].pids.update(
                            _reported_console_pids(result, tool_name)
                        )
                    result = await self._upstream.call_tool(
                        "execute_command", {**supplied, "agent_id": agent_id}
                    )
            async with self._lock:
                current = self._by_chat[chat_identity][purpose]
                if tool_name == "close_console":
                    pid = supplied.get("pid")
                    if isinstance(pid, int) and _confirmed_console_close(result, pid):
                        current.pids.discard(pid)
                else:
                    current.pids.update(_reported_console_pids(result, tool_name))
            return self._tag(result, purpose, agent_id)
        finally:
            async with self._lock:
                per_purpose = self._active_by_purpose[key] - 1
                if per_purpose:
                    self._active_by_purpose[key] = per_purpose
                else:
                    del self._active_by_purpose[key]
                remaining = self._active_by_chat[chat_identity] - 1
                if remaining:
                    self._active_by_chat[chat_identity] = remaining
                else:
                    del self._active_by_chat[chat_identity]
                if tool_name == "execute_command":
                    if result is None or not self._still_running(result):
                        self._busy.discard(key)
                elif tool_name in {"wait_for_completion", "cancel"}:
                    if (
                        result is not None
                        and not result.is_error
                        and not self._still_running(result)
                    ):
                        self._busy.discard(key)


    # Transferring existing consoles between chats.

    async def accept_sub_agents(
        self, destination_chat: str, source_chat_session_id: object
    ) -> types.CallToolResult:
        """Move all source purposes to an empty destination under one lock."""

        if (
            not isinstance(source_chat_session_id, str)
            or not source_chat_session_id.strip()
        ):
            return _error_result("source_chat_session_id must be a non-empty chat ID.")
        source_chat = source_chat_session_id.strip()
        if source_chat == destination_chat:
            return _error_result("Source and destination chat must differ.")
        async with self._lock:
            source_map = self._by_chat.get(source_chat)
            if not source_map:
                return _error_result(
                    "Source chat has no PowerShell subagents to transfer."
                )
            if self._by_chat.get(destination_chat):
                return _error_result(
                    "Destination chat already owns PowerShell subagents."
                )
            if (
                self._active_by_chat.get(source_chat, 0)
                or self._active_by_chat.get(destination_chat, 0)
                or any(chat == source_chat for chat, _ in self._busy)
                or any(
                    chat in {source_chat, destination_chat}
                    for chat, _ in self._disposing
                )
                or source_chat in self._disposing_chats
                or destination_chat in self._disposing_chats
            ):
                return _error_result(
                    "Cannot transfer while a source or destination subagent has "
                    "an active or pending operation."
                )
            # No await between removing the source key and installing the destination.
            self._by_chat[destination_chat] = self._by_chat.pop(source_chat)
            snapshot = {
                purpose: record.agent_id
                for purpose, record in self._by_chat[destination_chat].items()
            }
        result = {
            "status": "accepted",
            "source_chat_session_id": source_chat,
            "chat_session_id": destination_chat,
            "subagents": snapshot,
        }
        return types.CallToolResult(
            content=[
                types.TextContent(
                    type="text",
                    text=f"Transferred {len(snapshot)} subagent(s) from {source_chat} "
                    f"to {destination_chat}.",
                )
            ],
            structured_content=result,
        )
