# Recovering the Harbour Bicycle refund workflow

**Fictional walkthrough.** The same two digital workers and service adviser
from the [refund demo](../../teams/harbour-bicycle-refund/README.md) are reviewing the return of a bicycle
helmet. The order reader has changed. An isolated test lookup succeeds and
returns the order and policy references, but omits the return record
reference needed to verify that the helmet was received unused.

**Decision:** Hold the automated recommendation, send the case to the service
adviser and pause new reviews that rely on the changed reader. Keep the human
service available. The customer service manager owns the pause and the
decision to return the workers to service.

This example uses fictional review records alongside the existing
[work definition](../../teams/harbour-bicycle-refund/work.noid.json). The records describe intended decisions
and behaviour. The [runtime boundary](../../spec/runtime-boundary.md) explains
the separate responsibility for enforcement.

## RACI and decision rights

**R** does the work. **A** answers for the decision. **C** is consulted.
**I** is informed. A dash means the role has no assigned responsibility.
The order register supplies authoritative records. Accountability remains
with people.

| Decision or activity | Refund reviewer | Evidence checker | Service adviser | Customer service manager | Order-register custodian |
| --- | --- | --- | --- | --- | --- |
| Prepare an in-scope recommendation | R | C | A | — | — |
| Challenge the sources and record gaps | C | R | A | — | — |
| Take over, decide the refund and reconcile the case | I | I | A/R | I | C |
| Pause the affected activity and route cases manually | I | I | R | A | C |
| Prepare and run targeted requalification | I | C | R | A | R |
| Approve return to the same scope or continue the pause | I | I | C | A/R | C |

The manager owns the service. The adviser owns the individual decision.
The custodian can confirm the reader's version and records. Refund approval
and execution remain with the authorised human route throughout.

## Tool permissions

Role membership identifies eligible users of a tool. The actual grant pins
the allowed operation, purpose, resource, version and expiry. The source
reader is shared. Each worker receives a separate case-bound grant.

| Who | Interface and action | Scope and condition | During the pause |
| --- | --- | --- | --- |
| Refund reviewer | Fictional record reader · read | Assigned case's order, return and policy sources for recommendation. Approved reader version only. Ends at hand-back, closure or grant expiry, whichever is first. | New reads using the changed reader are held. The reviewer can provide the existing case evidence to the adviser. |
| Evidence checker | Fictional record reader · read | Its own grant for the same case. Verify source references for independent challenge. Same version and expiry rules. | Review the retained evidence and record the gap. New reads using the changed reader stay paused. |
| Service adviser | Order register · verify and handle manually | Assigned case under the adviser's normal service authority, with a decision and a reconciled register entry. | The manual route remains available. |
| Both digital workers | Refund, order mutation or customer contact | Prohibited for this work. The grants are bound to each worker and cannot be transferred. | Prohibition remains in force. |

The manager sponsors the work scope. The custodian applies or withdraws the
corresponding access. Missing, expired or withdrawn authority puts the work
back with a human even when the tool is technically reachable.

## From pause to return

| Stage | What happens | Fictional review record |
| --- | --- | --- |
| Detect | The team detects reader v2 before relying on it. The version change requires a pause. In a separate fixture test, the evidence checker finds the missing return reference. The reviewer holds the case. | **E-01** · fictional-return-001, order fictional-order-1042, reader v2 unapproved, return reference absent in test, recommendation held |
| Hand back | The adviser acknowledges the case. The manager keeps new automated reviews using that reader paused. The custodian withdraws affected grants. The adviser checks pending cases and routes them manually. | **E-02** · Pause decision, acknowledged hand-back and affected case list |
| Close the case | The adviser reads the authoritative return record directly, confirms the helmet was received unused and the order is within policy, approves the refund and reconciles the register entry. | **E-03** · fictional-return-1042 verified, refund approved by adviser, entry fictional-refund-1042 reconciled |
| Requalify | The custodian prepares a corrected reader revision. The adviser checks outcomes against known fictional cases. Verified proof with a current grant can proceed to human review. Missing or conflicting proof requires hand-back. A worker with no current grant must be denied the read. | **E-04** · Tested revision, expected and observed dispositions and reviewer |
| Restore and review | The manager approves the corrected revision for the same read-only tasks under fresh case-bound grants. The custodian applies them. The adviser reviews the first batch. If the evidence gap recurs, suspend the grants and return work to manual review. | **E-05** · Scope and revision approved, effective grant confirmation, review trigger and fallback |

Closing the customer's case and restoring the workers are separate decisions.
The team carries the lesson forward by proposing a clearer evidence
requirement and testing it. Any durable change to the work definition goes
through its own review and version history.

The version change reduces confidence for this case. The earlier record of
good work still describes the previous reader. Fresh test results, the
manager's decision and confirmation of effective access support assurance
for the corrected revision.

## KPIs for the next review

The service manager owns the [team scorecard](../../teams/harbour-bicycle-refund/governance/performance-and-development.md#scorecard).
The adviser compares like-for-like cases with the previous approved reader
and records the sample size, period, worker and reader versions. Manual and
worker-assisted outcomes remain separate in the comparison.

**Illustrative review entry.** Ten cases entered worker-assisted review.
Eight produced recommendations, six were accepted first pass and two were
accepted after avoidable rework. Two cases correctly went back to the adviser,
who closed one manually and left one pending. With 54 minutes of total human
effort to date, the owner records 6/8 first-pass acceptance, 2/10 avoidable
rework, 54/9 = 6 minutes per accepted outcome and 2/2 appropriate escalation.
The review identifies the pending case and keeps the small sample visible.

Record the denominator and mark empty samples as unavailable. These invented
numbers show how the scorecard works. Judging improvement requires a
comparable baseline and human review of the results.

## Take this into a design review

Ask who can stop the work, where the customer case goes while it is paused,
and which evidence the manager needs before allowing the same scope again.
The [governed work guide](governed-work-review.md) turns
those questions into a review for another team.
