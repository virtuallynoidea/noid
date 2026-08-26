# Framework and object model

Status: explanatory NOID `0.1` material

NOID starts with accepted work, not with a model or agent roster.

```mermaid
flowchart TD
    O["Outcome"] --> C["Required capabilities"]
    C --> D["Work definition"]
    D --> T["Team or crew"]
    T --> H["Accountable human"]
    T --> W["Digital workers"]
    T --> S["Authoritative services"]
    W --> K["Skills"]
    W --> U["Tools"]
    D --> F["Workflow and hand-offs"]
    D --> B["Authority and prohibitions"]
    D --> E["Evidence and acceptance"]
    E --> R["Review, learning and cost"]
```

## The allocation decision

A capability may be supplied by a person, deterministic service, workflow,
digital assistant or bounded agent. The work definition records the chosen
participants and the boundaries around their contribution. It should not
assume that the most agentic route is the best route.

## The authority rule

A skill describes how to perform a capability. A tool creates a possible
interface. Neither grants permission. Authority must be scoped to the work,
participant, action and current context, with a human-control path for
consequential decisions.

## The evidence rule

NOID treats outputs as outcomes only through an acceptance route. Evidence
connects the declared work, source records, worker result, human decision and
observed outcome so that review, economics and learning use the same record.
