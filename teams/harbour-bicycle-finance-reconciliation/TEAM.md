# Team: Harbour Bicycle Finance Reconciliation

Status: fictional, non-normative authoring card

## Identity

- ID: `harbour-bicycle-finance-reconciliation`
- Accountable owner: Finance manager
- Purpose: Verify that a completed refund matches its transaction record.
- Accepted outcome: The Finance reviewer closes a supported match or records a
  hold with a reason and a named next owner.
- Scope: Reconcile the assigned transaction against the hand-off and register.
  The Customer Service adviser owns the original refund decision.

## Participants

| Participant | Contribution | Boundary |
| --- | --- | --- |
| [Finance reconciliation worker](workers/finance-reconciliation-worker.md) | Compares the hand-off with the permitted register fields and drafts a match or exception | No approval, refund execution or ledger writes |
| Finance reviewer | Verifies the evidence and accepts, holds or closes the reconciliation | Acts using their own access and leaves a separate decision record |
| Finance manager | Owns the service, worker scope and grant decisions | Approves any change to the worker's remit |
| Register custodian | Applies and withdraws approved access | Records when access takes effect or ends |
| Customer Service adviser | Sends the approved refund reference and supplies updated evidence when needed | Owns decisions about the original refund |

## Work and authority

1. Receive the case, refund decision and transaction references, amount,
   currency and source revision.
2. Read the assigned transaction under a separate grant. Compare the
   evidence and return a recommendation to the Finance reviewer.
3. Have the Finance reviewer record closure for a supported match or record
   a hold and name who owes the next action.
4. Return the Finance decision reference and disposition to Customer Service.
   Close or withdraw the read grant when the reconciliation ends.

The [decision-rights and permission record](governance/decision-rights.md)
describes who can act and on what scope. The [worked hand-offs](handoffs.md)
show the same workflow with accepted and held decisions. A hand-off passes
evidence. The Finance grant is issued separately.

## Performance, qualification and development

- KPIs: correct matches, appropriate holds, reviewer rework and decision
  evidence coverage. The [team scorecard](governance/performance-and-development.md#scorecard)
  defines how each measure is counted.
- Qualification: the Finance manager reviews the worker's version, scope,
  evidence and limits in the [worker card](workers/finance-reconciliation-worker.md#qualification).
- Development: the [worked proposal](governance/performance-and-development.md#development-record)
  uses the stale-revision hold to plan a targeted evaluation of hand-off evidence.
- Stop and fallback: hold the automated comparison when access or evidence is
  insufficient. The Finance reviewer can manually handle assigned work, or
  leave it held with an owner and reason.

The records are illustrative. The refund team's executable demo has the v0.1
work definition. The [runtime boundary](../../spec/runtime-boundary.md)
describes how a connected system would enforce authority.
