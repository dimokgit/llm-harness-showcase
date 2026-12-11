# History Review

Inputs: exact chat URL, caller-owned review purpose and required response range. Full history means offset 0 and omitted count. For a bounded review, choose the smallest range sufficient for the purpose. Exclude an in-flight latest turn when reviewing earlier responses in the running chat.

Use the registered [Copy Chat Responses tool](../../../mcps/chrome_devtools_mcp/copy_chat_responses_contract.md).

```text
history = Local Chrome.copy_chat_responses(
    chat_url=chat_url,
    response_offset=required_offset,
    count=required_count,  # omit for all remaining history
    exclude_in_flight_latest=reviewing_running_chat
)

retain the full result; review bounded response-aligned portions from that capture when output is limited
    for oversized fields, expose ordered exact fragments keyed by parent UUID, assistant message ID or synthetic gap identity, response offset when known, field path (including prompt index), fragment index/count
    use metadata field paths for oversized metadata; preserve null, empty and missing distinctions
    prefer natural text boundaries; no manual reconstruction of serialized JSON
    account for missing, repeated or truncated portions

review every attributable answer with its same-parent user prompts for the caller's review purpose
if review is interrupted: resume unreviewed content from the same capture when available

coverage = complete only if:
    status=complete, complete=true
    required range and positional accounting are verified
    required content, association, delivery and semantic review are complete
    if full-history review:
        reached_oldest=true
        conversation opening is independently verified
else: coverage = incomplete

return material findings with supporting evidence, coverage and unresolved gaps
retain and report failure records and reasons for incomplete coverage, including collection failure
```
