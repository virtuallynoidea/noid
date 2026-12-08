# Finance Reconciliation

At Harbour Bicycle, Customer Service owns the refund decision. Finance owns
whether the completed refund matches the transaction register. One team
hands over evidence. The receiving team makes its own decision.

**Review question:** Can Finance establish that the intended refund settled
for the right amount and currency, using evidence it is permitted to rely on?

## Team and decision rights

Start at the [team card](TEAM.md) for the workflow and accountable owner.
The [decision-rights record](governance/decision-rights.md#decision-rights)
shows who prepares the comparison, decides whether to close or hold the
work, and approves or withdraws access.

## Permissions at the handoff

The worker receives a separate read grant for one transaction. In both
worked cases the grant is active. The receiving reviewer reaches different
decisions because the evidence differs. The worker returns a recommendation
through the workflow. The reviewer records the disposition with their own
case access. See the
[role-based access and case scope](governance/decision-rights.md#role-based-access-and-case-scope)
for the permitted action, fields, grant owner and end conditions.

## Follow the hand-offs

- [Accepted hand-off](handoffs.md#accepted-handoff) follows a match against current register evidence.
- [Held hand-off](handoffs.md#held-handoff) follows a request for fresh evidence after a revision change.

## Review and develop the worker

The [worker card](workers/finance-reconciliation-worker.md) describes the
role's permissions and qualification. The [performance and development
record](governance/performance-and-development.md) defines the measures and
uses the held case to propose a change for evaluation.

```text
teams/harbour-bicycle-finance-reconciliation/
├── README.md
├── TEAM.md
├── handoffs.md
├── workers/
│   └── finance-reconciliation-worker.md
└── governance/
    ├── decision-rights.md
    └── performance-and-development.md
```

These are fictional authoring records. The [refund team](../harbour-bicycle-refund/README.md)
contains the executable demo. The [runtime boundary](../../spec/runtime-boundary.md)
describes who would enforce permissions and verify evidence in operation.
