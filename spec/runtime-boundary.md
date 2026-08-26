# Runtime boundary

NOID ends at the declaration.

A connected runtime may read a work definition and map it to local controls,
but NOID `0.1` does not specify or verify that mapping.

The runtime remains responsible for:

- identity and authentication;
- authorisation and policy enforcement;
- prompt, model and tool selection;
- secret and data handling;
- execution, retry and failure behaviour;
- monitoring and incident response;
- evidence integrity and retention;
- human notifications and intervention;
- rollback, suspension and retirement; and
- testing the effective behaviour of the complete system.

## Safe integration rule

A runtime must not treat structural conformance as permission to execute. The
receiving organisation must separately decide whether the work is eligible,
approved and safe in its environment.

## Adapter declarations

This version deliberately does not define an adapter API. Future versions
may define a minimal public mapping boundary only after it can be shown that
the boundary is useful, independent and does not expose private runtime design.
