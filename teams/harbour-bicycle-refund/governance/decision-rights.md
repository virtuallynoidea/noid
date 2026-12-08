# Governance: Harbour Bicycle refund review

Status: fictional, non-normative authoring card  
Authoritative work definition: [`../work.noid.json`](../work.noid.json)

## Ownership and decision rights

- Accountable outcome owner: Customer service manager.
- Operational decision maker: Service adviser.
- Final decision: approve, change or reject the recommendation.
- Non-delegable decisions: customer outcome, policy exception and any
  transaction.

## Authority and human control

- Digital-worker authority ends at preparation and challenge.
- Every recommendation receives human review.
- The service adviser may redirect, override or stop the route.
- The customer service manager may pause or withdraw the work definition.
- Escalation: digital worker → service adviser → customer service manager.

## Role-based access and case scope

| Eligible role | Interface and action | Scope and limits |
| --- | --- | --- |
| Refund reviewer | Use the fictional record reader to read the assigned order, return and policy references and prepare a recommendation | Approved reader revision, assigned case, recommendation only |
| Evidence checker | Independently read the same case sources under its own grant and record gaps in the evidence | Approved reader revision, assigned case, evidence challenge only |
| Service adviser | Verify the order register and handle the refund through the manual route | Assigned case and the adviser's own service authority |

The manager approves scope and the order-register custodian applies a
separate read grant to each worker. A worker must have an effective grant
bound to the case, action and approved reader revision. The grant ends at
hand-back, closure, withdrawal or expiry. The custodian can withdraw grants
during a pause. Neither worker can execute a refund, edit the order or contact
the customer. See the [worked RACI and permissions](../../../docs/reference/refund-recovery-example.md#raci-and-decision-rights).

## Evidence and assurance

- Source evidence: fictional order, return and policy identifiers.
- Decision evidence: recommendation, challenge result and human decision.
- Outcome evidence: recorded transaction state after the human decision.
- Independent challenge: evidence checker.
- Evidence owner: customer service manager for this fictional demonstration.

## Lifecycle and change

- Initial state: `proposed`.
- Review trigger: before use and after any policy, definition, worker, tool,
  incident or evidence change.
- Change approval: customer service manager.
- Rollback or withdrawal: pause new work and use manual review.
- Learning rule: feedback creates a visible proposal, never a silent live edit.
