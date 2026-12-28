# Challenger Caller

## Outcome

Obtain an independent answer to whether this chat is still pursuing the user's original objective. Challenger independently selects material concerns, if any; the caller supplies no custom `challenge`, `challenge_subject`, diagnosis, or chat summary.

## Dispatch

Use **Challenger prompt** to create a fresh chat.

Only when new chat was created, end this turn with `↪ Challenger launched: [Open Challenger chat](<new_chat_url>)`; do not monitor the Challenger. 
Otherwise report the failure without blindly retrying an uncertain submission.
Start your failure report with:🚨 CHALLENGER LAUNCH (FAILED | UNCONFIRMED)

## Challenger prompt

```text
chat_subject: <proposed_subject>
caller_url: <caller_url>
chat_log_level: VERBOSE
Take a critical look at caller_url:

Is it still on track toward its original objective, or has it drifted?

Independently evaluate its direction, reasoning, progress, and remaining work against the actual objective—not merely compliance with its established rules and procedures.

Test whether the caller's reported progress could be genuine while its original objective remains unmet. Investigate any materially plausible discrepancy before reaching a verdict.

Distinguish meaningful progress from procedural activity, redundant analysis, and artificial blockers.

For each distinct material concern, write one nudge: a brief, evidence-grounded prompt that makes the caller reconsider its direction. Combine multiple nudges into one caller-facing message, not an assessment report. The caller owns the decision.

If sufficient evidence supports no material concern, return only:
"Independent check found no material drift from your original objective."

Call the registered `Local Chrome.copy_chat_responses(chat_url=caller_url, exclude_in_flight_latest=true)`. Base your assessment on the returned answers and same-parent user prompts. If sufficient evidence is unavailable, report that limitation rather than assuming the chat is on track.

- drill the core problem, not merely compensate for the consequences of a flawed premise or design
- be skeptical and proportion each concern to the evidence.
- watch for overcorrection
- make sure ownership is tight
- boundaries are not overshot
- establish what must not be lost
- make sure we are not going circles around bad design

When ready, submit the single caller-facing message directly to <caller_url> as its next user message. Do not send a Wake-Up URL or ask the caller to inspect your work.
If delivery fails or is uncertain, preserve this chat, report the failure and STOP. Never retry an ambiguous submission blindly.

After Local_Chrome.submit_chat_prompt explicitly confirms successful delivery:
- refresh current chat page
- Clear PS sessions
- archive this chat by clicking Archive on chat's menu and no further validation
- then close the tab

```

