# Joining an active pytest run and retaining its result.
# Inspection excerpt only. Surrounding code and dependencies omitted.

def _joined_tool_result(result: HandlerResult) -> HandlerResult:
    """Project a joined receipt without modifying the producer's wire result."""
    if not isinstance(result, dict):
        return result
    payload = result.get("structuredContent")
    if not isinstance(payload, dict) or payload.get("execution_attempt") != "fresh":
        return result

    joined = copy.deepcopy(result)
    updated = joined["structuredContent"]
    updated["execution_attempt"] = "joined"
    updated["duplicate_execution_warning"] = (
        "Identical Local Code call repeated while the original execution was still running; "
        "the existing execution was joined instead of starting a second child."
    )
    contents = joined.get("content")
    if isinstance(contents, list):
        for item in contents:
            if not isinstance(item, dict) or item.get("type") != "text":
                continue
            try:
                text_payload = json.loads(item.get("text", ""))
            except (TypeError, ValueError):
                continue
            if text_payload == payload:
                item["text"] = json.dumps(updated, ensure_ascii=False)
    return joined

# Diagnostic tracing class omitted.
def _lookup_pytest_result(
    completer: SingleFlightCompleter[tuple[str, str], HandlerResult], scope: str, fingerprint: str
) -> dict[str, object] | None:
    """Bind the validated key and reconstruct a fresh SDK response from the original payload."""
    hit = completer.replay_for((scope, fingerprint))
    if hit is None:
        return None
    # Only successful SDK responses with a tracked execution reach the retained set.
    assert isinstance(hit.value, dict)
    payload = copy.deepcopy(hit.value["structuredContent"])
    assert isinstance(payload, dict)
    payload["execution_attempt"] = "replayed"
    payload["same_call_retry_after_seconds"] = round(max(0.0, hit.expires_at - tools._duplicate_monotonic_time()), 3)
    payload["duplicate_execution_warning"] = (
        "Identical Local Code call repeated within 60 seconds of pytest completion. "
        "The prior completed result was replayed. Wait the reported `same_call_retry_after_seconds` "
        "before retrying for a fresh execution; `same_call_fresh_after` is informational only."
    )
    return payload


class _ToolCallSingleFlight:
    """Join standard tool requests within one tool and opaque caller scope."""

    def __init__(self) -> None:
        self._groups: dict[str, SingleFlightGroup[tuple[str, str], HandlerResult]] = {
            "run_pytest": SingleFlightGroup(
                retention_seconds=tools._PYTEST_REPLAY_SECONDS,
                max_results=PYTEST_MAX_RESULTS,
                clock=tools._duplicate_monotonic_time,
            ),
        }
        self._tasks: set[asyncio.Task[None]] = set()

        # Trace configuration and shutdown handling omitted.
    def _start(
        self,
        completer: SingleFlightCompleter[tuple[str, str], HandlerResult],
        context: ServerRequestContext[Any, Any],
        call_next: CallNext,
        call_id: int,
        pytest_scope: str | None,
    ) -> None:
        """Detach one producer from the HTTP caller's cancellable observation."""
        task = asyncio.create_task(self._produce(completer, context, call_next, call_id, pytest_scope))
        self._tasks.add(task)
        task.add_done_callback(self._tasks.discard)

    async def _produce(
        self,
        completer: SingleFlightCompleter[tuple[str, str], HandlerResult],
        context: ServerRequestContext[Any, Any],
        call_next: CallNext,
        call_id: int,
        pytest_scope: str | None,
    ) -> None:
        if self._trace is not None:
            self._trace.record("producer-start", call_id)
        lookup = partial(_lookup_pytest_result, completer, pytest_scope) if pytest_scope is not None else None
        token = tools.pytest_replay_lookup.set(lookup)
        try:
            result = await call_next(context)
        except BaseException as error:
            completer.fail(error)
            if self._trace is not None:
                self._trace.record("producer-terminal", call_id, status="error")
        else:
            payload = (
                result.get("structuredContent") if isinstance(result, dict) and not result.get("isError") else None
            )
            # The completer already excludes replay hits, even when the SDK projects a new response.
            retain = pytest_scope is not None and tools.is_replay_eligible(payload)
            completer.succeed(result, retain=retain)
            if self._trace is not None:
                self._trace.record("producer-terminal", call_id, status="success")
        finally:
            tools.pytest_replay_lookup.reset(token)

    async def __call__(self, ctx: ServerRequestContext[Any, Any], call_next: CallNext) -> HandlerResult:
        """Intercept before SDK tool argument validation, binding, and default expansion."""
        if ctx.method != "tools/call":
            return await call_next(ctx)
        trace = self._trace
        call_id = trace.next_call() if trace is not None else 0
        if not isinstance(ctx.params, Mapping):
            if trace is not None:
                trace.record("arrival", call_id, status="not-tool-call")
                trace.record("decision", call_id, status="bypass")
            return await call_next(ctx)
        name = ctx.params.get("name")
        resolved = resolve_chat_identity(ctx.meta)
        scope = resolved.session if resolved.kind == "chatgpt" else None
        if trace is not None:
            trace.record(
                "arrival",
                call_id,
                scope_state=resolved.openai_state,
                tool_digest=trace.digest("tool", name) if isinstance(name, str) and name else None,
            )
        if not isinstance(name, str) or not name or scope is None:
            if trace is not None:
                trace.record("decision", call_id, status="bypass")
            return await call_next(ctx)
        try:
            # Include field presence: missing arguments, {}, and explicit defaults are distinct.
            raw = json.dumps(
                ["arguments" in ctx.params, ctx.params.get("arguments")],
                sort_keys=True,
                separators=(",", ":"),
                ensure_ascii=False,
                allow_nan=False,
            )
        except (TypeError, ValueError):
            if trace is not None:
                trace.record("args", call_id, status="uncanonicalizable")
                trace.record("decision", call_id, status="bypass")
            return await call_next(ctx)

        # Detailed request tracing omitted.
        if name not in self._groups:
            self._groups[name] = SingleFlightGroup()
        pytest_scope = opaque_chatgpt_session_key(scope) if name == "run_pytest" else None
        flight = self._groups[name].get_or_start(
            (scope, raw),
            lambda completer: self._start(completer, ctx, call_next, call_id, pytest_scope),
            defer_replay=pytest_scope is not None,
        )
        if trace is not None:
            trace.record("decision", call_id, status="new" if flight.is_new else "join")
        try:
            result = await flight.completion.wait_async()
        except asyncio.CancelledError:
            if trace is not None:
                trace.record("observer-detached", call_id)
            raise
        except BaseException:
            if trace is not None:
                trace.record("observer-resolved", call_id, status="error")
            raise
        if trace is not None:
            trace.record("observer-resolved", call_id, status="success")
        return result if flight.is_new else _joined_tool_result(result)
