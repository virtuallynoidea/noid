# Decision 0001 — keep the first public contract small

**State:** accepted for the `0.1` release direction  
**Last reconciled:** 2026-08-25

## Decision

The first NOID public release will use one work-definition schema rather than
separate schemas for agents, skills, tools, workflows, governance controls and
runtime adapters.

## Reason

One small contract is easier for a public reader to inspect. It demonstrates
the proposition without exposing or accidentally recreating a private
implementation architecture.

## Consequences

- examples focus on governed work rather than agent configuration;
- the checker validates structural completeness only;
- runtime and assurance mechanics remain out of scope; and
- future schemas must earn inclusion through evidence, provenance review and a
  new release decision.
