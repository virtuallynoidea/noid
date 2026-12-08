# Reviewing governed work

Use this guide when a digital worker takes on a recurring role or works across
team boundaries. Start with a concrete outcome and a human who can accept
it. The [refund recovery example](refund-recovery-example.md) fills
in these questions for a fictional service.

| Review | Questions for the owner | Evidence to ask for |
| --- | --- | --- |
| Define the work | What will be accepted? Who owns the service and who can close an individual case? | Work definition, decision rights and acceptance criteria |
| Qualify the worker | Which worker and version can carry this scope? How was it evaluated, including when it should stop? | Representative positive and negative results, known limits and review triggers |
| Grant authority | Who can grant or withdraw access? Which operations and records may the worker use, for what purpose and for how long? | A versioned grant, its approval and evidence that the runtime enforced it |
| Accept the result | Can the receiving person verify the source, challenge the recommendation and see the final disposition? | Source references, exceptions, human decision and reconciliation with the authoritative record |
| Maintain the service | What changes or incidents trigger reassessment? Who covers the work during a pause? | Change record, affected scope, fallback, test results, return decision and follow-up |

Use **RACI** for responsibility: Responsible, Accountable, Consulted and
Informed. Use **role-based access control (RBAC)** to assign permissions and
bind sensitive use to the relevant action, record scope, purpose and current
grant. Name the owner who makes the decision even when a worker prepares the
evidence. A delegation must remain inside the authority granted for the work.

Measure accepted outcomes, rework, review effort and appropriate escalation.
Keep the sample and case mix visible so a change in demand does not look like
a change in performance. A properly escalated case is useful evidence of
boundary behaviour.

Review the worker's controls and the framework's controls separately. An
operating owner manages worker access, incident response and return to service.
A framework maintainer reviews changes to the specification, templates and
validation, records compatibility and publishes a versioned change through
the project's [governance process](../../GOVERNANCE.md).

## ISO/IEC 42001 context

NOID can help teams document responsibilities, intended controls and evidence
for an organisation's AI management system. [ISO/IEC 42001](https://www.iso.org/insights/iso-42001-explained)
addresses that management system. An organisation determines its scope,
applicable controls and evidence needs. Any certification concerns the
management system within its assessed scope. An individual worker's
qualification, structural validation of a NOID definition and evidence that
a control operated answer separate questions.

## Try NOID on one hand-off

Run a short review with the person who sends the work, the person who
receives it and whoever owns the relevant access. Choose an ordinary work item
and use fictional or redacted evidence.

1. **Write the decision.** Record the outcome, what counts as acceptance and
   the human accountable for it. List the smallest evidentiary packet the
   receiver needs. Use the [team template](../../templates/TEAM.template.md).
2. **Walk through two stops.** First give the receiving worker a valid grant
   and stale evidence. Then give it current evidence and an expired grant.
   Record who acts next, whether a read takes place and what receipt survives.
   Compare with the [held Finance case](../../teams/harbour-bicycle-finance-reconciliation/handoffs.md#held-handoff)
   and the [expired-access receipt](#worked-expired-access-receipt).
3. **Choose one measure.** Name its owner, denominator and evidence source.
   Record a baseline on comparable work before proposing an improvement.
   Use the [Finance scorecard](../../teams/harbour-bicycle-finance-reconciliation/governance/performance-and-development.md#scorecard)
   as a worked example.

The output is one reviewable work decision, one example each of an evidence
hold and an access stop, and one measure for the next review.

### Worked expired-access receipt

In this fictional exercise, the hand-off carries current evidence. The Finance
worker's grant expires before it requests the register read.

| Record | Fictional result |
| --- | --- |
| Requested action | At 12:05, the Finance reconciliation worker requests a read of assigned transaction `fictional-refund-1044` under grant `FG-1044`. |
| Access decision | The register denies the request. The grant expired at 12:00. |
| Evidence returned | No register data was returned. The worker reports the access stop to the Finance reviewer. |
| Next owner | The Finance reviewer keeps the reconciliation open. If the worker still needs to read the transaction, the reviewer requests a fresh grant through the Finance manager and register custodian. |

This guide is explanatory. The [runtime boundary](../../spec/runtime-boundary.md)
describes where the work definition ends and enforcement begins.
