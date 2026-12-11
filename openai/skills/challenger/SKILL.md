---
name: challenger
description: >
  Independently assess whether a chat remains on track toward its original objective.
  The caller delegates one fixed, unbiased prompt; the Challenger submits its own
  conclusion directly to the caller as a supervisory user turn.
skill_type: router
---

# Challenger

When reviewing or changing Challenger's own design, read [rationale.md](rationale.md) for the reasoning behind prior choices. That file is background, not an execution procedure for an ordinary delegated examination.

- **Originating chat:** when invoking an independent examination of its own work, read `openai/skills/challenger/caller.md` and dispatch its constant prompt without choosing a critique or review subject.
- **Delegated Challenger:** when asked by the fixed "Take a critical look at this chat" prompt to examine another chat, perform that examination independently. The invitation owns the review criteria, direct return, and conditional cleanup. Do not recursively challenge this examination or load another review procedure.
- If neither role is established, report the missing role instead of guessing.
