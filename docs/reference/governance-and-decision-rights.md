# Governance and decision rights

An accountable person owns the outcome. Workers perform defined actions and
produce evidence. The connected systems control access and record the actual
behaviour. Put the decision rights alongside the work so a reviewer can tell
who may act when the ordinary path breaks.

## Name the decision owner

| Decision | Accountable owner | Evidence that should survive |
| --- | --- | --- |
| Approve the refund and hand over its evidence | Customer Service adviser | Source references, approved refund and hand-off identifier |
| Assess the matching transaction | Finance reviewer owns the human outcome. The Finance worker prepares a match or exception. | Scoped register read and the worker's recommendation |
| Issue or withdraw the Finance read grant | Finance manager approves scope. The register custodian applies it. | Holder, operation, assigned record, purpose, expiry and evidence of the effective grant |
| Accept or hold reconciliation | Finance reviewer | Decision, rationale, evidence revision, closure or named next owner |
| Pause or restore automated refund review after a reader change | Customer Service manager | Affected work, pause and hand-back record, targeted requalification, approved scope and follow-up |

The [refund recovery RACI](refund-recovery-example.md#raci-and-decision-rights)
assigns responsibility across the refund team. The
[Finance permission table](../../teams/harbour-bicycle-finance-reconciliation/governance/decision-rights.md#role-based-access-and-case-scope)
specifies the recipient's operations and access. Owning a task, holding a
role and possessing a current grant are separate facts.

## Decide before work and at the point of action

1. **Define the work.** Name the outcome, accountable human, sources, allowed
   actions, prohibited actions and grounds for acceptance.
2. **Grant the smallest scope.** Bind the operation to the person or worker,
   the assigned record, the purpose and the review or expiry conditions. A
   shared tool description can be reused across teams. Each use needs its
   own authority.
3. **Check before the action.** The connected system checks the active grant
   and applicable restrictions at use. The decision-maker checks that the
   evidence supports this action. Record the exception and route it to the
   right person if either check falls short.
4. **Close with a decision.** Record who accepted or held the outcome, the
   evidence version and the next owner. Reconcile against the authoritative
   record before calling the result complete.

## When something changes

| Situation | Response |
| --- | --- |
| Finance has access but the evidence is stale | Hold reconciliation, retain the receipt and ask the adviser for current evidence. The customer decision remains with Customer Service. |
| A permission is expired or withdrawn | Stop the affected action. Return the case to the authorised human. Check the effective grant before allowing work to resume. |
| The order reader changes and return evidence can no longer be verified | Pause affected automated reviews. Route open work manually, test the changed dependency and have the service owner approve the same bounded scope before restoring it. |
| Review finds a recurring mistake or excessive rework | Record the learning proposal, test the change on comparable cases, then approve and measure it. Keep the previous definition available for rollback. |

Suggested review measures include first-pass acceptance, appropriate
escalation, rework and human effort per accepted outcome. Compare like work and
record sample size and version. An improvement proposal and a successful test
are evidence for a decision. The accountable owner approves any change in scope.

## Governing the worker and governing NOID

The operating organisation owns effective permissions, service continuity,
review and risk. NOID maintainers own versioned changes to the public
specification, examples and validation. A work definition describes the
intended control and its evidence, while an actual control needs enforcement
and operational verification. See the [runtime boundary](../../spec/runtime-boundary.md)
and [project governance](../../GOVERNANCE.md).

For a review you can run with your own team, use the
[governed work guide](governed-work-review.md), including its ISO/IEC 42001
management-system context.

The [Agent HR qualification cards](agent-hr-qualification.md) show what
evidence each manager reviews when continuing or restoring work. Use
[identity and observability](identity-and-observability.md) to decide what the
systems should enforce and record at the point of action.
