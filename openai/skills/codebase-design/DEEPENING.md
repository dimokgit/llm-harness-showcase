# Deepening Guidance

Use this reference when a design task asks how to combine a shallow cluster while preserving the right dependency seams and test surface.

## Dependency classes

- **In-process dependencies:** merge them into the deep module when that improves locality; test through the resulting interface directly.
- **Locally substitutable dependencies:** use the available local stand-in inside tests. Keep that seam internal unless callers genuinely need it.
- **Remote but owned dependencies:** when production and test implementations both justify variation, define a port at the seam. Keep domain logic in the deep module, inject the production transport as one adapter, and use an in-memory adapter in tests.
- **True external dependencies:** inject the external capability behind the narrow interface the module needs and substitute a test adapter or mock at that seam.

## Seam discipline

A single implementation is weak evidence for a port. Prefer an explicit seam when at least two justified adapters make the variation real. Internal test seams stay internal; testing needs alone do not make them part of the module's external interface.

## Testing strategy

Test observable behavior through the deep module's interface. Once those tests cover the behavior formerly distributed across shallow modules, replace obsolete shallow-module tests instead of layering both suites indefinitely. Tests should survive internal refactors when the interface contract is unchanged.

This reference is adapted from the upstream `DEEPENING.md` subject doctrine; provenance and license notice are in [UPSTREAM.md](UPSTREAM.md).
