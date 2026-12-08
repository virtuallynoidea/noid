# Teams

Status: public structure; examples are fictional and non-normative

A NOID team is the outcome-specific place where people, digital workers and
authoritative services are brought together with explicit accountability,
authority, evidence and human control.

Each team can contain:

- one authoritative `work.noid.json` definition;
- a `TEAM.md` summary for human review;
- team-bound worker cards;
- local skills that should not be reused outside the outcome;
- workflow and governance cards;
- fictional fixtures and deterministic proof; and
- references to approved reusable material under [`shared/`](../shared/).

| Harbour Bicycle team | Outcome | Start here |
| --- | --- | --- |
| Customer Service | Review and decide a refund | [Team card](harbour-bicycle-refund/TEAM.md) · [Runnable demo](harbour-bicycle-refund/README.md) |
| Finance Reconciliation | Decide whether the refund reconciles with the transaction register | [Team card](harbour-bicycle-finance-reconciliation/TEAM.md) · [Accepted and held hand-offs](harbour-bicycle-finance-reconciliation/handoffs.md) |

## Follow a decision through the files

1. Open a team card for the outcome, roles and human decision owner.
2. Open a worker card for role permissions, the case-bound grant, evidence
   supporting qualification, and the development exercise.
3. Open the team's governance records to see who can act, what gets measured
   and how an improvement is evaluated and approved.
4. Compare the [accepted hand-off](harbour-bicycle-finance-reconciliation/handoffs.md#accepted-handoff)
   with the [held hand-off](harbour-bicycle-finance-reconciliation/handoffs.md#held-handoff).
   Follow the grant and source revision to the two different Finance decisions.

Use the [short hand-off exercise](../docs/reference/governed-work-review.md#try-noid-on-one-hand-off)
to apply the same review to a work item you own.

The Finance team is an explanatory example. Its worked receipts show
reliance on evidence and a separate Finance decision. The refund demo
remains the runnable example with the v0.1 work definition.

Putting a file under `teams/` does not approve or deploy it. Team cards are
non-normative projections; `work.noid.json` remains the v0.1 machine-readable
definition, and connected systems remain responsible for enforcement.
