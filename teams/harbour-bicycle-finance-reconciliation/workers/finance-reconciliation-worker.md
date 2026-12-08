# Worker: Finance reconciliation worker

Status: fictional, non-normative authoring card  
Team: [Harbour Bicycle Finance Reconciliation](../TEAM.md)

## Identity and contribution

- ID: `finance-reconciliation-worker`
- Reviewed revision: `finance-reconciliation-r1`
- Accountable owner: Finance manager
- Human peer: Finance reviewer
- Contribution: Compare the approved refund hand-off with the assigned
  transaction and draft a match or an exception, citing the register revision.
- Decision boundary: The Finance reviewer accepts, holds or closes the Finance
  task. The Customer Service adviser owns the refund decision.

## Role and tool permissions

- Eligible role: Finance reconciliation worker.
- Register read: Read reference, amount, currency, settlement state and
  revision for the one assigned transaction. The Finance manager approves
  the scope and the custodian applies the read grant. It ends at closure,
  withdrawal or expiry.
- Worker output: Return a match or exception recommendation to the Finance
  reviewer through the workflow.
- Case decision: The Finance reviewer records the disposition in the Finance
  case using their own access.
- Prohibited: Write to the register or the Finance case, issue or amend a
  refund, or access unrelated records.
- Hand back: Stop on unavailable access. Flag missing or conflicting evidence
  for the Finance reviewer, including a stale source revision when amounts
  agree. The reviewer asks Customer Service for current evidence.

See the [role and grant record](../governance/decision-rights.md#role-based-access-and-case-scope).

## Qualification

The fictional review covers the two worked cases for this revision and scope.
In [`HO-1042-1`](../handoffs.md#accepted-handoff), the worker reports a
current match and the Finance reviewer closes in `FIN-1042-1`. In
[`HO-1043-1`](../handoffs.md#held-handoff), the worker detects stale
evidence and the Finance reviewer holds in `FIN-1043-1`.

The Finance manager's illustrated decision is to continue the same
read-and-recommend scope. Before widening use or changing the register or
grant model, test expired, withdrawn and out-of-scope access, as well as
current matches and stale evidence. Two worked examples establish the
review basis. A wider operating sample is still needed.

## KPIs and development

- Review correct matches, appropriate holds, reviewer rework and linked
  decision evidence against the [team scorecard](../governance/performance-and-development.md#scorecard).
  The Finance reviewer records why any output needed correction.
- Development exercise: Differentiate stale evidence, conflicting evidence and
  missing access. Use the [worked proposal](../governance/performance-and-development.md#development-record)
  to evaluate whether the exception tells the reviewer who should act next.
- Review trigger: A material tool, grant or evidence change, repeated rework,
  or a missing decision receipt. The Finance reviewer handles assigned work
  manually during a pause and reconciles open cases before restart.
