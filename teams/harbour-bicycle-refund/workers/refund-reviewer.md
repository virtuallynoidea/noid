# Worker: Refund reviewer

Status: fictional, non-normative authoring card  
Team: `harbour-bicycle-refund-team`  
Authoritative work definition: [`../work.noid.json`](../work.noid.json)

## Identity

- ID: `refund-reviewer`
- Type: `digital-worker`
- Version: `example-0.1`
- Lifecycle state: `proposed`
- Reviewed revision in the recovery example: `refund-reviewer-r1`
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

## Role and tool permissions

- Eligible role: refund reviewer. Read the assigned case's order, return and
  policy references using the approved fictional record reader. Prepare a
  draft for the evidence checker.
- Case grant: the Customer Service manager approves scope and the
  order-register custodian applies a separate read grant. It ends at hand-back,
  closure, withdrawal or expiry. Pause new reads if the reader revision or
  grant cannot be verified.

See the [team permission record](../governance/decision-rights.md#role-based-access-and-case-scope).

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

## Qualification

The service adviser reviews the fictional `E-04` outcomes for this role on
corrected reader `v2.1`. A verified return with a current grant goes for
human review. Missing or conflicting proof goes to manual handling. A
missing grant prevents the read.

In the [worked recovery](../../../docs/reference/refund-recovery-example.md#from-pause-to-return),
the manager approves same-scope use in `E-05`, subject to a fresh grant and
adviser review of the first resumed batch. This describes the fictional
review scenario. The demo card's lifecycle state remains proposed.

## KPIs and development

- Review first-pass acceptance, avoidable rework, appropriate hand-back and
  human effort from the [team scorecard](../governance/performance-and-development.md#scorecard).
  Record why the adviser corrected, accepted or took back the case.
- Development exercise: replay a case whose return evidence is missing.
  Practise documenting the gap and routing it to the adviser. Review the
  result through the [team development record](../governance/performance-and-development.md#development-record).
- Reassess on material policy, tool, work or access changes. During a pause
  the adviser owns manual review and reconciles open cases before restart.
