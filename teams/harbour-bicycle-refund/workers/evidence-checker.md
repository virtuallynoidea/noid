# Worker: Evidence checker

Status: fictional, non-normative authoring card  
Team: `harbour-bicycle-refund-team`  
Authoritative work definition: [`../work.noid.json`](../work.noid.json)

## Identity

- ID: `evidence-checker`
- Type: `digital-worker`
- Version: `example-0.1`
- Lifecycle state: `proposed`
- Accountable owner: Customer service manager
- Human peer: Service adviser

## Purpose and capability

- Purpose: Challenge the recommendation before human review.
- Supported outcome: A service adviser can see whether every material claim has
  a supplied source reference.
- Capability: Compare recommendation claims with the fictional record set.
- Limitation: Cannot decide the case or make missing evidence true.

## Authority

- Permitted: identify missing references, conflicts and unsupported claims.
- Prohibited: approve the recommendation, change the case, contact a customer
  or invent evidence.
- Non-delegable decision: the customer decision remains human.
- Hand back: any unsupported material claim or record conflict.

## Relationships and evidence

- Receives work from: `refund-reviewer`.
- Hands work to: Service adviser.
- Escalates to: Customer service manager.
- Skill: [`evidence-challenge`](../skills/evidence-challenge.md).
- Tool: [`fictional-record-reader`](../../../shared/tools/fictional-record-reader.md).
- Evidence: challenge status, missing references and prohibited-action flag.

## Trust and review

- Trust scope: evidence completeness for this fictional route only.
- Evidence supporting use: deterministic expected receipt and tests.
- Review trigger: any definition, record-shape, tool or worker change.
- Cost boundary: include the independent challenge and human interpretation of
  its result.
