# Copy Chat Responses

Interface excerpt from the full Local Chrome tool contract.

## Interface

```text
copy_chat_responses(
    chat_url,                        # existing https://chatgpt.com conversation
    response_offset=0,               # integer >= 0
    count=OMITTED,                   # optional integer >= 1; omission means all remaining
    exclude_in_flight_latest=false,
)
```

Resolve the unique open target by exact conversation ID, independent of tab selection/focus. Missing, ambiguous or changed target identity is an error. Copy returns assistant answers with same-parent prompt provenance, not a complete user-message or attachment transcript. Coverage is limited to observed client-loaded history, not server exhaustion or unobserved changes.
