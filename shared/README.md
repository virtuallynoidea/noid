# Shared public components

Status: fictional, non-normative reference layer

The `shared/` layer shows where reusable public components can be made visible
without pretending that reuse creates universal authority.

```text
shared/
├── workers/       # reusable worker-blueprint guidance
├── skills/        # reusable capability methods
├── tools/         # reusable interface descriptions
├── workflows/     # reusable hand-off patterns
└── governance/    # reusable review and decision-rights patterns
```

Every shared component should declare an ID, version, owner, purpose,
provenance, boundaries, dependencies, evidence and change path. A team that
uses it must still bind the exact version to its own outcome, authority, data
scope, human-control route and lifecycle state.

Shared means reusable by reference. It does **not** mean globally trusted,
automatically available, authorised for every team or silently updated in
place.

NOID's framework remains in [`spec/`](../spec/), [`schemas/`](../schemas/) and
[`templates/`](../templates/). This folder does not duplicate a runtime,
private catalogue, production prompt library or deployment package.
