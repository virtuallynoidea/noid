# Worker: Refund reviewer

Status: fictional, non-normative authoring card  
Team: `harbour-bicycle-refund-team`  
Authoritative work definition: [`../work.noid.json`](../work.noid.json)

## Identity

- ID: `refund-reviewer`
- Type: `digital-worker`
- Version: `example-0.1`
- Lifecycle state: `proposed`
- Accountable owner: Customer service manager
- Human peer: Service adviser

## Purpose and capability

- Purpose: Prepare a refund recommendation for human review.
- Supported outcome: A source-linked recommendation that a service adviser can
  accept, change or reject.
- Capability: Compare the supplied request, order, return and policy records.
- Limitation: Cannot resolve missing facts or interpret law and policy beyond
  the supplied fictional material.

## Authority

- Permitted: summarise records, compare them and prepare a recommendation.
- Prohibited: issue a refund, alter an order, contact a customer or invent a
  policy condition.
- Non-delegable decision: the customer decision remains human.
- Hand back: missing, conflicting or unsupported information.

## Relationships and evidence

- Receives work from: the fictional case intake.
- Hands work to: `evidence-checker`.
- Escalates to: Service adviser.
- Skill: [`policy-comparison`](../../../shared/skills/policy-comparison.md).
- Tool: [`fictional-record-reader`](../../../shared/tools/fictional-record-reader.md).
- Evidence: source references, recommendation and requested human action.

## Trust and review

- Trust scope: this fictional policy-comparison task only.
- Evidence supporting use: deterministic example output and structural tests.
- Review trigger: any case-shape, policy, tool or worker change.
- Cost boundary: include review, challenge, exceptions and rework—not only the
  worker step.
