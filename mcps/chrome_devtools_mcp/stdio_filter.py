# Showcase excerpt from the original package; surrounding code omitted.

class _LocalToolAdapter:

    def _handle_create_fresh_chat_with_prompt(
        self,
        request_id: str | int | float,
        arguments: object,
        session_key: str | None,
        line: bytes,
    ) -> tuple[bytes | None, bytes | None]:
        """Create one same-Project destination with whole-operation duplicate protection."""

        if session_key is None:
            return None, _tool_call_result_line(
                request_id,
                'create_fresh_chat_with_prompt requires non-empty params._meta["openai/session"].',
                is_error=True,
                template_line=line,
            )
        if not isinstance(arguments, Mapping) or not (
            {"text"} <= set(arguments) <= {"text", "timeout_seconds"}
        ):
            return None, _tool_call_result_line(
                request_id, "create_fresh_chat_with_prompt requires text and optional timeout_seconds.",
                is_error=True, template_line=line,
            )
        started_at = _LOCAL_TOOL_STARTED_AT.get()
        if started_at is None:
            started_at = self._monotonic()
        timeout_seconds = arguments.get("timeout_seconds", 60)
        if type(timeout_seconds) is not int or not 1 <= timeout_seconds <= 600:
            return None, _tool_call_result_line(
                request_id, "timeout_seconds must be an integer from 1 to 600.",
                is_error=True, template_line=line,
            )
        deadline_at = started_at + timeout_seconds
        text = arguments.get("text")
        if not isinstance(text, str) or not text:
            return None, _tool_call_result_line(
                request_id,
                "text must be a non-empty string.",
                is_error=True,
                template_line=line,
            )

        with self._lock:
            conversation_id = self._chat_conversation_bindings.get(session_key)
        if conversation_id is None:
            return None, _tool_call_result_line(
                request_id,
                "create_fresh_chat_with_prompt requires a registered current chat; "
                "call get_current_chat first.",
                is_error=True,
                template_line=line,
            )

        try:
            if self._monotonic() >= deadline_at:
                raise RuntimeError("create_fresh_chat_with_prompt timeout before source lookup.")
            resolved = self._get_current_chat(conversation_id)
            if self._monotonic() >= deadline_at:
                raise RuntimeError("create_fresh_chat_with_prompt whole-operation timeout during source lookup; no destination created.")
            resolved_conversation_id = resolved.get("conversation_id")
            source_chat_url = resolved.get("url")
            if resolved_conversation_id != conversation_id:
                raise RuntimeError(
                    "get_current_chat helper returned a different conversation_id"
                )
            if not isinstance(source_chat_url, str) or not source_chat_url:
                raise RuntimeError("get_current_chat helper returned no url")
        except (OSError, RuntimeError, ValueError) as error:
            self._tool_failure_recorder.record_exception(
                request_id=request_id,
                tool_name="create_fresh_chat_with_prompt",
                phase="source_resolution",
                error=error,
            )
            return None, _tool_call_result_line(
                request_id,
                str(error),
                is_error=True,
                template_line=line,
            )

        now = self._monotonic()
        fingerprint = _tool_call_fingerprint(
            "create_fresh_chat_with_prompt",
            _browser_effect_arguments("create_fresh_chat_with_prompt", arguments),
        )
        guard_key = (session_key, fingerprint)
        with self._lock:
            self._prune_rapid_fresh_chat_guards(now)
            guard = self._rapid_fresh_chat_guards.get(guard_key)
            if guard is not None:
                guard.last_seen = now
                outcome = guard.state
                receipt = (
                    "Local Chrome fresh-chat suppression receipt: "
                    "kind=rapid_duplicate_suppressed; "
                    f"prior_outcome={outcome}; effect_reexecuted=false."
                )
                if outcome == "submitted" and guard.result is not None:
                    destination_url = guard.result.get("destination_url")
                    response = _tool_call_structured_result_line(
                        request_id,
                        guard.result,
                        "Fresh chat already created and first prompt submitted; "
                        f"destination_url={destination_url}",
                        template_line=line,
                    )
                elif outcome == "ambiguous":
                    response = _tool_call_result_line(
                        request_id,
                        "Rapid identical create_fresh_chat_with_prompt call suppressed "
                        "because the prior create/dispatch outcome remains ambiguous; "
                        "no browser effect was reexecuted.",
                        is_error=True,
                        template_line=line,
                    )
                else:
                    raise RuntimeError(
                        "create_fresh_chat_with_prompt guard has an unexpected state."
                    )
                return None, _response_with_receipt(response, receipt)

        protected_outcome: Literal["submitted", "ambiguous"] | None = None
        result_data: dict[str, object] | None = None
        failure_phase = "helper"
        dispatched = False
        try:
            if self._monotonic() >= deadline_at:
                raise RuntimeError(
                    "create_fresh_chat_with_prompt whole-operation timeout before dispatch; "
                    "no destination creation attempted."
                )
            dispatched = True
            result = self._create_fresh_chat_with_prompt(source_chat_url, text)
            if self._monotonic() >= deadline_at:
                raise RuntimeError(
                    "Fresh-chat outcome is ambiguous after destination creation: "
                    "whole-operation timeout; destination and first message may already exist."
                )
            failure_phase = "result_validation"
            destination_url = result.get("destination_url")
            submitted = result.get("submitted")
            if (
                not isinstance(destination_url, str)
                or not destination_url
                or submitted is not True
            ):
                raise RuntimeError(
                    "Fresh-chat outcome is ambiguous after destination creation: "
                    "helper returned an invalid success result."
                )
            result_data = {
                "destination_url": destination_url,
                "submitted": True,
            }
            response = _tool_call_structured_result_line(
                request_id,
                result_data,
                "Fresh chat created and first prompt submitted; "
                f"destination_url={destination_url}",
                template_line=line,
            )
            protected_outcome = "submitted"
        except (OSError, RuntimeError, ValueError) as error:
            self._tool_failure_recorder.record_exception(
                request_id=request_id,
                tool_name="create_fresh_chat_with_prompt",
                phase=failure_phase,
                error=error,
            )
            detail = str(error)
            if dispatched and detail == "Identity worker timed out":
                detail = "Fresh-chat outcome is ambiguous after destination creation: " + detail
            if detail.startswith(
                "Fresh-chat outcome is ambiguous after destination creation:"
            ):
                protected_outcome = "ambiguous"
            response = _tool_call_result_line(
                request_id,
                detail,
                is_error=True,
                template_line=line,
            )

        if _decode_jsonrpc_line(response) is None:
            raise RuntimeError(
                "create_fresh_chat_with_prompt produced an invalid local JSON-RPC response."
            )
        if protected_outcome is not None:
            with self._lock:
                self._rapid_fresh_chat_guards[guard_key] = _RapidFreshChatGuard(
                    state=protected_outcome,
                    last_seen=self._monotonic(),
                    result=result_data,
                )
        return None, response
