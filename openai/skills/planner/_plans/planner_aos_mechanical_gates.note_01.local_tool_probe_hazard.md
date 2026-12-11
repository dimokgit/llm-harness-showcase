# Local Tool Probe Hazard

This lane exposed an operational hazard: do not create dry-run Local tool probes merely to prove a tool recipient is callable or to satisfy tool-surface uncertainty.

Prefer necessary lane artifact reads/writes. If a Local tool call is blocked before a normal response, follow the blocked-call gate: retry the exact call only when allowed, then continue from available state or report the blocker.

This note is a reusable reasoning correction for future planner/AOS work. It is not an implementation task.
