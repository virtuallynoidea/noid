# Team: Harbour Bicycle refund review

Status: fictional, non-normative authoring card  
Authoritative work definition: [`work.noid.json`](work.noid.json)

## Identity

- ID: `harbour-bicycle-refund-team`
- Accountable owner: Customer service manager
- Purpose: Prepare and challenge a policy-based refund recommendation.
- Accepted outcome: A service adviser receives a complete, source-linked
  recommendation and makes the final decision.
- Scope: One invented return case and its fictional records.

## Participants

| Participant | Type | Responsibility | Hard boundary |
| --- | --- | --- | --- |
| Service adviser | Human | Review the evidence and decide the case | Final decision cannot be delegated |
| Refund reviewer | Digital worker | Prepare a policy-based recommendation | Cannot transact or contact a customer |
| Evidence checker | Digital worker | Challenge the recommendation and references | Cannot approve or invent evidence |
| Order register | Authoritative service | Supply the recorded order and return state | Is not treated as an agent |

## Capabilities

- Compare supplied case facts with a fictional policy.
- Challenge claims against source references.
- Prepare a reviewable hand-off for human judgement.

## Team-local and shared components

- Team-local worker cards: [`workers/`](workers/)
- Team-local challenge skill: [`skills/evidence-challenge.md`](skills/evidence-challenge.md)
- Shared comparison skill: [`../../shared/skills/policy-comparison.md`](../../shared/skills/policy-comparison.md)
- Shared fictional reader: [`../../shared/tools/fictional-record-reader.md`](../../shared/tools/fictional-record-reader.md)
- Team workflow: [`workflows/refund-review.md`](workflows/refund-review.md)
- Team decision rights: [`governance/decision-rights.md`](governance/decision-rights.md)

## Hand-off

```text
Fictional case → refund reviewer → evidence checker → service adviser
                                                       └→ order register
```

## Shared rules

- The service adviser makes the final decision.
- Neither digital worker can execute a refund or contact a customer.
- Every recommendation names the fictional records that support it.
- Missing or conflicting information returns to the service adviser.
- Feedback may propose a change; it cannot modify the active team silently.

## Operation

- Evidence: source references, challenge result and human decision.
- Authoritative records: the fictional order register and recorded human
  decision.
- Exception owner: Customer service manager.
- Stop path: pause the work definition and route new cases to manual review.
- Review trigger: before use and whenever the fictional policy changes.
