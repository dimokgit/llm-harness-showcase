---
name: codebase-design
description: >
  Guide codebase design using deep-module, interface, seam, adapter, leverage, locality,
  deletion-test, and test-surface reasoning. Use when designing or restructuring modules,
  deciding whether a wrapper earns its interface, locating seams or adapters, deepening
  shallow clusters, or improving testability and AI navigability.
skill_type: guidance
---

# Codebase Design

Use this skill as bounded software-design judgment. Existing project, Planner, Review, Scope, and patch/validation owners keep their workflow and mutation authority.

## Core model

- **Module** — any unit with an interface and an implementation; the scale may be a function, class, package, or larger slice.
- **Interface** — everything a caller must understand to use the module correctly, including invariants, ordering, errors, configuration, and material performance constraints.
- **Depth** — leverage delivered through the interface. Prefer a small learnable interface that hides substantial useful behavior.
- **Seam** — the place where behavior can vary without editing the caller. Choose seam placement separately from the implementation behind it.
- **Adapter** — a concrete implementation that fills an interface at a seam.
- **Leverage** — capability callers receive per unit of interface they must learn.
- **Locality** — concentration of change, bugs, knowledge, and verification behind one interface rather than across callers.

## Design judgments

Prefer deep modules over wrappers that mostly repeat underlying behavior. Use the deletion test: if deleting the module merely redistributes the same complexity across callers, the module was earning its keep; if the complexity disappears, the layer was likely shallow.

Treat the interface as the normal test surface. A design that requires callers or tests to know internal structure is evidence that the interface may be exposing the wrong seam.

A seam should correspond to real variation. One implementation alone is weak evidence for an abstraction; multiple justified implementations or environments make the seam concrete.

For dependency-specific deepening decisions, read [DEEPENING.md](DEEPENING.md).

## Testability

Prefer interfaces that accept dependencies, return observable results, keep side effects behind owned seams, and expose only the surface callers genuinely need. Internal seams may exist for implementation purposes without becoming part of the external interface.

## Provenance

This local guidance adapts subject doctrine from Matt Pocock's `codebase-design` skill while excluding its host-specific orchestration. See [UPSTREAM.md](UPSTREAM.md) for source and license notice.
