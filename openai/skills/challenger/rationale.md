# Challenger — Design Rationale

This document explains why non-obvious Challenger decisions were made. It is background for reviewing or changing the design, **not** a second execution contract. [SKILL.md](SKILL.md) and [caller.md](caller.md) own runtime behavior.

## Independent, objective-first review

**Choice:** The caller sends a fixed invitation with the source chat URL and derived Challenger chat subject substituted. Challenger independently examines the conversation and returns one concise nudge per distinct material concern, or a brief neutral no-concern message. All nudges share one delivery.

**Why:** Caller-supplied hypotheses bias the examination. Focused nudges expose consequential doubt while leaving the decision with the caller; evidence grounds each nudge without turning the response into a lengthy report.

**Rejected:** Custom `challenge_subject`, caller-supplied defect hypotheses, mandatory `\\SCOPE \\DRILL` as an additional child workflow, and prescriptive course corrections.

**Revised 2026-11-07:** Supersedes the earlier rejection of one-nudge-or-abstain output. Its evidence-loss concern is addressed by requiring an evidence-grounded question, not a comprehensive returned assessment.

**Revised 2026-11-08:** Multiple independent material concerns may produce multiple nudges, but only one submission. A no-concern message reports the finding without authorizing further work.

## Direct nudge, ordinary inbound handling

**Choice:** Challenger submits its nudges or neutral no-concern message as one user message. The source chat handles it as ordinary user input.

**Why:** ChatGPT already processes incoming user messages. A Challenger-specific receive, acknowledge, retrieve, evaluate, or resume protocol would duplicate that behavior, adding coupled state and failure paths without solving a separate problem. Ordinary two-chat delegations retain their Wake-Up route; this direct-result route is deliberately narrow.

**Rejected:** Challenger Wake-Up URL, caller retrieval of the child answer, and dedicated incoming-result handling. The caller still owns decisions about its original task; the Challenger nudge does not acquire higher authority because of its provenance.

## Caller termination and launch receipt

**Choice:** Once dispatch is explicitly confirmed, the caller ends its turn with a visible link to the launched Challenger chat. It does not observe delivery or coordinate child cleanup.

**Why:** The caller's job is delegation, not supervising the examiner. Waiting, polling, or assisting cleanup creates unnecessary coupling and can contaminate self-cleanup acceptance evidence. The visible outbound receipt has a distinct purpose: proving *which chat was launched*. Removing it during the return-protocol simplification was a regression, so it was restored.

**Rejected:** A paused/waiting state, monitoring the child, caller cleanup, and removal of the outbound launch receipt. The outbound receipt must not be confused with the rejected *inbound* return protocol.

## Cleanup after confirmed delivery

**Choice:** Challenger deletes its disposable conversation and closes its tab only after explicit successful submission. Ambiguous or failed delivery preserves the child.

**Why:** Deleting before confirmation risks losing the assessment. Blindly retrying an ambiguous submission risks duplicate user messages. This failure boundary belongs to Challenger, not the source chat.

## Acceptance evidence and limits — 2026-11-07

An initial live run established direct user-turn delivery and conversation deletion, but **could not prove child-only tab closure** because the caller intervened in tab cleanup.

A later isolated observer-only run established:
- One Challenger launch with a visible, correctly linked dispatch receipt.
- The independent assessment arriving as a new **user** turn, not a Wake-Up URL.
- No caller-side retrieval, result-monitoring, or cleanup procedure.
- The child conversation absent from a freshly loaded Coder project view.
- The child tab disappearing without any observer close action.
- The former child URL redirecting home with a conversation-access error.

**Verdict:** PASS for those externally observed behaviors. The child's internal submit/delete/close tool receipts were not captured in full; external evidence does not establish an exact internal call trace. No second launch or additional cleanup intervention was needed. The revised nudge output has not been validated by these transport tests.

## Provenance

- Design discussion and acceptance observations: <source-chat-url>
- Initial implementation: `03100e842f62bf66e8499dcbe0565e77cdd0fd14` — `Route Challenger via direct user-turn assessment and self-cleanup`.
