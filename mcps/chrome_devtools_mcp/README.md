# Local Chrome

Local Chrome adapts Chrome DevTools MCP for work in ChatGPT. A skill can use the browser tools to inspect a page or use a ChatGPT-specific tool to carry work into a fresh conversation.

`create_fresh_chat_with_prompt` opens a conversation in the same ChatGPT Project, submits the supplied first message, and returns the destination URL when submission is confirmed.

## Confirming a fresh chat and handling a repeated request

The [browser helper](create_fresh_chat_with_prompt.mjs) submits the first message and waits for a destination URL in the source Project. The [MCP adapter](stdio_filter.py) returns the confirmed URL and reuses the result for a rapid identical request.

The [adapter test](tests/test_service_lifecycle.py) uses a fake clock and a recording browser helper. The first request and its immediate duplicate produce one creation call. A later intentional request produces a second.

The original test runs in the full package. These source excerpts are provided for inspection.
