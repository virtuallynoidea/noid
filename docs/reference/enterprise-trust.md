# Enterprise trust

When one team hands work to another, the receiving team decides whether it
can rely on the evidence for its own purpose. In the fictional Harbour Bicycle
case, Customer Service confirms the refund decision. Finance independently
decides whether that refund reconciles against the transaction register.

## Make the reliance decision explicit

| Question | What Finance checks | What changes the decision |
| --- | --- | --- |
| Who supplied the evidence? | The named adviser was authorised to decide the refund and hand over the case. | Unconfirmed origin or decision owner requires clarification. |
| May this worker act now? | The worker has its own current read grant for the assigned transaction and reconciliation purpose. | An expired, withdrawn or out-of-scope grant stops the read. The reviewer routes it to the grant owner. |
| Is the evidence fit for this decision? | The approved refund and the authoritative transaction agree on reference, amount and currency. Finance verifies settlement and checks the cited revision. | A stale, missing or conflicting record keeps the Finance task open. |
| Who accepts the outcome? | The Finance worker prepares a match or exception. The Finance reviewer records the disposition and why. | Unresolved evidence goes back to the adviser. An amended hand-off gets a fresh Finance decision. |

The same sending team can have a good track record and still submit an
outdated record. Reliance is scoped to a particular work item, sender,
receiver, purpose and evidence. The recipient's own authority applies even
when it trusts the sender.

## Confidence, trust and assurance in the same case

- **Confidence** concerns this judgement now. A matching amount is useful
  evidence, but the revision discrepancy leaves settlement evidence in the
  submitted packet unfit for acceptance.
- **Trust** is earned within scope. Previous reliable hand-offs can justify
  reliance on the adviser for the refund decision. Finance still owns the
  reconciliation and independently checks settlement.
- **Assurance** comes from the evidence someone can examine later. The source
  decision, scoped grant, register read and reviewer receipt together explain
  what Finance was entitled to do and why it closed or held the task.

## A decision record someone else can review

Keep enough to answer who acted, under what authority, using which version of
the evidence, and who owns the next step. The receipts below use fictional
identifiers already shown in the hand-offs.

| Record element | Accepted | Held |
| --- | --- | --- |
| Request and authority | `HO-1042-1` and separate, case-bound grant `FG-1042` | `HO-1043-1` and separate, case-bound grant `FG-1043` |
| Evidence used | Hand-off revision 3, verified against register revision 3 | Hand-off revision 4, register read shows revision 5 |
| Accountable decision | Finance reviewer records `FIN-1042-1` and closes reconciliation | Finance reviewer records `FIN-1043-1` and leaves reconciliation open |
| Result and next action | Closure receipt goes to Customer Service. The read grant ends. | Adviser supplies current evidence linked to the original request. Finance checks current authority and records a new decision. |

If the grant were unavailable, Finance would record the access issue and use
the authorised human route. If a case is held on evidence, preserve that
decision even after a correction. An auditor or reviewer should be able to
tell which evidence belonged to each decision.

[Accepted hand-off](../../teams/harbour-bicycle-finance-reconciliation/handoffs.md#accepted-handoff) ·
[Held hand-off](../../teams/harbour-bicycle-finance-reconciliation/handoffs.md#held-handoff) ·
[Governance and decision rights](governance-and-decision-rights.md)

To build the evidence behind these decisions, use
[identity and observability](identity-and-observability.md). It shows where
to capture the verified caller, enforcement decision, source revision and
human disposition, including when those records are missing.
