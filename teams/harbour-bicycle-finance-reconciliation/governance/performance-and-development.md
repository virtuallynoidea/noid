# Performance and development: Finance reconciliation

Status: fictional, non-normative authoring card  
Team: [Harbour Bicycle Finance Reconciliation](../TEAM.md)

## Scorecard

The Finance manager owns the scorecard. The reviewer uses hand-offs, scoped
register evidence and Finance decision records as the sources. Record the
review period, case type, worker and tool revisions and sample size. Review
manual and worker-assisted cases in separate cohorts.

| KPI | Count | Review question |
| --- | --- | --- |
| Correct match recommendation | Worker match recommendations confirmed by the reviewer ÷ worker match recommendations reviewed | Can the reviewer rely on the cited settlement evidence? |
| Appropriate hold | Worker exception recommendations where the reviewer agrees closure should wait ÷ reviewed cases the reviewer confirms should be held | Does the worker recognise when the case needs further evidence? |
| Reviewer rework | Worker comparisons needing material correction ÷ worker comparisons reviewed | What should change in the evidence, workflow or worker? |
| Decision evidence coverage | Finance dispositions with a linked hand-off, source evidence or documented gap, reviewer and reason ÷ Finance dispositions reviewed | Can someone reconstruct why the case closed or remains open? |

The [two worked receipts](../handoffs.md) show one confirmed match, one
appropriate hold and two linked decision records. They are different cases
that illustrate what to count. Review a comparable sample before judging
performance. Record a zero denominator as unavailable.

## Development record

| Step | Worked record |
| --- | --- |
| Observation | In `FIN-1043-1` the worker correctly identified stale evidence. The hold remains open while Customer Service supplies an updated reference. |
| Proposal | The reviewer proposes making the source revision, discrepancy and next owner explicit in the worker's draft exception to reduce reviewer rework. |
| Evaluation | Replay current-evidence and stale-evidence cases with the existing scope. Include absent, expired and wrong-transaction grant cases. The expected result is a reviewable match or exception where access permits, and a stopped read where access fails. |
| Decision | Proposed. The Finance manager reviews the evaluation before authorising a version change. The existing role and grant boundaries apply throughout. |
| Follow-up and fallback | Compare appropriate holds, reviewer rework and evidence coverage across comparable cases. If the change obscures the next action or weakens an access stop, restore the prior reviewed version or route comparisons manually. |

The exercise develops exception handling for the worker and helps the
reviewer distinguish a training issue from missing upstream evidence.
