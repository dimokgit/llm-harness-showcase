# Showcase excerpt from the original package; surrounding code omitted.

def test_named_and_default_are_independent_and_none_selects_default() -> None:
    async def scenario() -> None:
        stock = Stock116()
        router = NamedSessionRouter(stock)
        await router.route(
            "chat-a", "execute_command", {"pipeline": "INCREMENT", "subagent": "tests"}
        )
        await router.route(
            "chat-a", "execute_command", {"pipeline": "INCREMENT", "subagent": None}
        )
        await router.route(
            "chat-a", "execute_command", {"pipeline": "INCREMENT", "subagent": "tests"}
        )
        assert stock.create_count == 2
        assert stock.values == {"sa-00000001": 2, "sa-00000002": 1}
        assert router.get_sub_agents("chat-a") == {
            "chat_session_id": "chat-a",
            "subagents": {"tests": "sa-00000001", "default": "sa-00000002"},
        }

    asyncio.run(scenario())


# Checking the transfer with a simulated PowerShell backend.

def test_handover_moves_entire_map_and_reuses_original_runspaces() -> None:
    async def scenario() -> None:
        stock = Stock116()
        router = NamedSessionRouter(stock)
        await router.route(
            "source", "execute_command", {"pipeline": "INCREMENT", "subagent": "tests"}
        )
        await router.route("source", "execute_command", {"pipeline": "INCREMENT"})
        original = router.get_sub_agents("source")["subagents"]
        assert set(original) == {"tests", "default"}
        original_calls = stock.create_count

        reply = await router.accept_sub_agents("destination", "source")
        assert not reply.is_error
        assert router.get_sub_agents("source")["subagents"] == {}
        assert router.get_sub_agents("destination")["subagents"] == original
        assert stock.create_count == original_calls

        missing = await router.route(
            "source", "wait_for_completion", {"subagent": "tests"}
        )
        assert missing.is_error
        assert stock.create_count == original_calls
        for purpose in ("tests", "default"):
            continuation = await router.route(
                "destination",
                "execute_command",
                {"pipeline": "INCREMENT", "subagent": purpose},
            )
            assert not continuation.is_error
            assert continuation.structured_content is not None
            assert continuation.structured_content["agent_id"] == original[purpose]
            assert stock.values[original[purpose]] == 2
        assert stock.create_count == original_calls
        await router.route(
            "source", "execute_command", {"pipeline": "INCREMENT", "subagent": "tests"}
        )
        assert stock.create_count == original_calls + 1
        assert (
            router.get_sub_agents("source")["subagents"]["tests"]
            not in original.values()
        )

    asyncio.run(scenario())
