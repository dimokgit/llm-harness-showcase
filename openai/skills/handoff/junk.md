# Junk-cluttered chat audit

`\HANDOFF \JUNK` audits whether a fresh chat would inherit unreliable context. Report-only: no pruning, prompt composition, or transfer.

```text
truth = current user decisions + governing source owners + verified current behavior
chat = compare model-visible conversation with truth; mark unavailable history unknown
context = openai/_chat_context/<chat_subject>/context.md
    absent or retired -> no active context cleanup
    active -> audit complete context.md against truth for stale, contradictory, or redundant claims
              invoke \CONTEXT \REC only for useful knowledge missing from maintained owners
plan = resolve the active plan/task, if any
    present -> delegate \PLAN \RELEVANCE <exact repo-relative path>
    absent -> no plan cleanup
report = each source's status, concrete evidence, exact repair owner/path, and blockers
```

Treat resurfacing rejected decisions, conflicting correction layers, and experiments mistaken for deployed behavior as contamination; length alone is not. Assess the plan and context against independent evidence, not their own authority claims.

Audit findings are proposals, not accepted material updates: active Chat Context persistence does not run during this report-only audit. Propose only the smallest owner-scoped correction that preserves still-valid decisions and evidence. Request explicit approval before mutations. Once corrections are authorized, the owning workflows repair and verify the durable sources; only then use ordinary `\HANDOFF \PROMPT` for review and `\HANDOFF` for a separately requested transfer. Unreadable required sources or unresolved authority conflicts block a clean verdict.
