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
