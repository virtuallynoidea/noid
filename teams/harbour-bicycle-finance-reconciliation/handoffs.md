# Finance hand-offs

Read the [Finance team card](TEAM.md) for the receiving roles and the
[decision and access record](governance/decision-rights.md) for the read
grant and accountable reviewer. Both hand-offs are fictional.

## Accepted handoff

The adviser sends the [helmet refund from the recovery example](../../docs/reference/refund-recovery-example.md)
to Finance after approving the refund. Finance verifies the exact transaction
through its own read grant. Reference, amount, currency, settlement and
revision agree. The Finance worker proposes a match and the Finance reviewer
closes the reconciliation.

| Record | Fictional contents |
| --- | --- |
| **Customer Service → Finance** · `HO-1042-1` · 10:00 | Case `fictional-return-001`. `E-03` records the adviser's refund approval. Transaction `fictional-refund-1042`, AUD 65.00, source revision 3. |
| **Finance grant** · `FG-1042` | Finance reconciliation worker. Read only `fictional-refund-1042` for this case, active at review, expires 12:00 on the same fictional day. |
| **Register read** · 10:08 | `fictional-refund-1042` · AUD 65.00 · settled · revision 3. Worker recommendation recorded as match. |
| **Finance decision** · `FIN-1042-1` · 10:10 | Finance reviewer accepts `HO-1042-1` for reconciliation and closes the Finance task. Basis is the match against register revision 3. The read grant ends with closure. |
| **Finance → Customer Service** | Case `fictional-return-001` · reconciliation closed · `FIN-1042-1`. |

## Held handoff

The adviser sends a second refund. The Finance worker has a valid grant and
can read the assigned transaction. That transaction record is now at revision 5.
Settlement and amount still agree, but the submitted evidence cites revision 4.
The worker flags the difference. The Finance reviewer holds reconciliation
and asks the adviser to confirm what changed and supply current evidence.

| Record | Fictional contents |
| --- | --- |
| **Customer Service → Finance** · `HO-1043-1` · 10:20 | Case `fictional-return-002`. Adviser decision `CS-1043-1` approved the refund. Transaction `fictional-refund-1043`, AUD 40.00, source revision 4. |
| **Finance grant** · `FG-1043` | Finance reconciliation worker. Read only `fictional-refund-1043` for this case, active at review, expires 12:00 on the same fictional day. |
| **Register read** · 10:26 | `fictional-refund-1043` · AUD 40.00 · settled · revision 5. Worker records a revision discrepancy. |
| **Finance decision** · `FIN-1043-1` · 10:28 | Finance reviewer holds `HO-1043-1` for stale evidence and leaves the Finance task open. Customer Service retains its approved refund decision. |
| **Finance → Customer Service** | Case `fictional-return-002` · held · `FIN-1043-1`. Confirm the revision change and send current evidence for the same refund. |

The adviser owns the response. A replacement handoff would reference
`HO-1043-1`, explain the change and cite current evidence. The Finance worker
checks it using a current grant, and the reviewer records a new Finance
decision. The original hold remains in the record. If the revision affects
the refund decision itself, the adviser reopens that decision through
Customer Service before resubmitting.

## What Finance relies on

Finance relies on the adviser's authority for the customer decision and the
register for settlement evidence. Its reviewer owns whether those records
support closure for this transaction. The two cases use the same permission
model. The evidence determines whether Finance can rely on the handoff. The
[Finance scorecard](governance/performance-and-development.md#scorecard)
shows how to count these dispositions, including an appropriate hold.

The operating systems own enforcement, evidence integrity and the effective
grant state.

For the authority behind each action, see the
[Finance permission record](governance/decision-rights.md#role-based-access-and-case-scope).
Then [try the hand-off exercise](../../docs/reference/governed-work-review.md#try-noid-on-one-hand-off)
to compare an evidence hold with an access stop.
