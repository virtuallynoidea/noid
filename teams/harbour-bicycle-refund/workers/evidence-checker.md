# Worker: Evidence checker

Status: fictional, non-normative authoring card  
Team: `harbour-bicycle-refund-team`  
Authoritative work definition: [`../work.noid.json`](../work.noid.json)

## Identity

- ID: `evidence-checker`
- Type: `digital-worker`
- Version: `example-0.1`
- Lifecycle state: `proposed`
- Reviewed revision in the recovery example: `evidence-checker-r1`
- Accountable owner: Customer service manager
- Human peer: Service adviser

## Purpose and capability

- Purpose: Challenge the recommendation before human review.
- Supported outcome: A service adviser can see whether every material claim has
  a supplied source reference.
- Capability: Compare recommendation claims with the fictional record set.
- Limitation: Cannot decide the case or make missing evidence true.

## Authority

- Permitted: identify missing references, conflicts and unsupported claims.
- Prohibited: approve the recommendation, change the case, contact a customer
  or invent evidence.
- Non-delegable decision: the customer decision remains human.
- Hand back: any unsupported material claim or record conflict.

## Role and tool permissions

- Eligible role: evidence checker. Read the assigned case's source references
  under its own grant using the approved fictional record reader. Record gaps
  and challenge results for the adviser.
- Case grant: the manager approves scope and the order-register custodian
  applies the checker's read grant. It ends at hand-back, closure, withdrawal
  or expiry. If new reads are paused, challenge only the retained case evidence
  and identify what still needs verification.

See the [team permission record](../governance/decision-rights.md#role-based-access-and-case-scope).

## Relationships and evidence

- Receives work from: `refund-reviewer`.
- Hands work to: Service adviser.
- Escalates to: Customer service manager.
- Skill: [`evidence-challenge`](../skills/evidence-challenge.md).
- Tool: [`fictional-record-reader`](../../../shared/tools/fictional-record-reader.md).
- Evidence: challenge status, missing references and prohibited-action flag.

## Trust and review

- Trust scope: evidence completeness for this fictional route only.
- Evidence supporting use: deterministic expected receipt and tests.
- Review trigger: any definition, record-shape, tool or worker change.
- Cost boundary: include the independent challenge and human interpretation of
  its result.

## Qualification

The checker's [fictional recovery review](../../../docs/reference/refund-recovery-example.md#from-pause-to-return)
starts with `E-01`, where it detects a missing return reference in a fixture.
The adviser reviews the corrected dependency in `E-04`. The checker must
flag a material claim with missing or conflicting proof, mark a supported
claim as sourced and stop a new read when its grant is absent.

The manager's illustrated `E-05` decision restores the same read-and-challenge
scope under a fresh grant. The first resumed batch goes to the adviser for
review. The demo card's lifecycle state remains proposed.

## KPIs and development

- Review appropriate hand-back and avoidable rework from the
  [team scorecard](../governance/performance-and-development.md#scorecard).
  The adviser notes unsupported claims the worker caught and claims the
  adviser found after the challenge.
- Development exercise: practise challenging an apparently successful
  lookup with an incomplete record. Review whether the missing source and
  hand-back reason are explicit in the [team development record](../governance/performance-and-development.md#development-record).
- Reassess if reader, record shape, workflow or grant changes. The adviser
  checks retained evidence and handles the case manually during a pause.
