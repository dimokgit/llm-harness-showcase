# Showcase excerpt from the original package; surrounding code omitted.

def test_create_fresh_chat_with_prompt_guard_and_result_contract() -> None:
    """The composite write should require registration and suppress exact duplicate creation."""

    clock = [100.0]
    creates: list[tuple[str, str]] = []

    def resolve_current(conversation_id: str) -> dict[str, object]:
        return {
            "conversation_id": conversation_id,
            "url": (f"https://chatgpt.com/g/g-p-project-coder/c/{conversation_id}"),
        }

    def create_fresh(source_chat_url: str, text: str) -> dict[str, object]:
        creates.append((source_chat_url, text))
        return {
            "destination_url": (
                "https://chatgpt.com/g/g-p-project-coder/c/destination-id"
            ),
            "submitted": True,
        }

    adapter = _LocalToolAdapter(
        register_current_chat=lambda _nonce, _remaining_seconds: {"conversation_id": "source-id", "url": "https://chatgpt.com/c/source-id"},
        get_current_chat=resolve_current,
        create_fresh_chat_with_prompt=create_fresh,
        monotonic=lambda: clock[0],
    )

    def call(
        request_id: int,
        name: str,
        arguments: dict[str, object],
        *,
        session: str = "chat-a",
    ) -> dict[str, Any]:
        request = {
            "jsonrpc": "2.0",
            "id": request_id,
            "method": "tools/call",
            "params": {
                "name": name,
                "arguments": arguments,
                "_meta": {"openai/session": session},
            },
        }
        forwarded, response = adapter.adapt_client_line(
            (json.dumps(request, separators=(",", ":")) + "\n").encode()
        )
        assert forwarded is None
        assert response is not None
        parsed: Any = json.loads(response)
        assert isinstance(parsed, dict)
        return parsed

    missing = call(1, "create_fresh_chat_with_prompt", {"text": "continue"})
    assert missing["result"]["isError"] is True
    assert "get_current_chat" in missing["result"]["content"][0]["text"]
    assert creates == []

    registered = call(2, "register_current_chat", {"nonce": "nonce"})
    assert registered["result"]["isError"] is False

    first = call(3, "create_fresh_chat_with_prompt", {"text": "continue"})
    assert first["result"]["isError"] is False
    assert first["result"]["structuredContent"] == {
        "destination_url": ("https://chatgpt.com/g/g-p-project-coder/c/destination-id"),
        "submitted": True,
    }
    assert creates == [
        (
            "https://chatgpt.com/g/g-p-project-coder/c/source-id",
            "continue",
        )
    ]

    clock[0] = 101.0
    duplicate = call(4, "create_fresh_chat_with_prompt", {"text": "continue"})
    assert duplicate["result"]["isError"] is False
    assert (
        duplicate["result"]["structuredContent"] == first["result"]["structuredContent"]
    )
    duplicate_texts = [item["text"] for item in duplicate["result"]["content"]]
    assert any("kind=rapid_duplicate_suppressed" in text for text in duplicate_texts)
    assert any("effect_reexecuted=false" in text for text in duplicate_texts)
    assert len(creates) == 1

    clock[0] = 132.0
    later_intentional = call(5, "create_fresh_chat_with_prompt", {"text": "continue"})
    assert later_intentional["result"]["isError"] is False
    assert len(creates) == 2
