# Workflow: Refund review

Status: fictional, non-normative authoring card  
Authoritative work definition: [`../work.noid.json`](../work.noid.json)

## Outcome and trigger

- Purpose: Prepare a challenged refund recommendation for human judgement.
- Trigger: an invented return request with the required records.
- Accepted outcome: the service adviser receives complete evidence and records
  a final decision.
- Accountable owner: Customer service manager.

## Stages

| Stage | Participant | Capability or skill | Gate | Evidence |
| --- | --- | --- | --- | --- |
| Prepare | Refund reviewer | Policy comparison | Records must be present | Recommendation and references |
| Challenge | Evidence checker | Evidence challenge | Unsupported claims hand back | Challenge result |
| Decide | Service adviser | Human judgement | Mandatory human decision | Accepted, changed or rejected |
| Transact | Order register | Authoritative service | Outside the digital-worker route | Recorded transaction state |

## Exceptions and control

- Human intervention: the service adviser can request information, change the
  recommendation or handle the case manually.
- Non-delegable decision: approve, change or reject the refund recommendation.
- Stop condition: missing/conflicting records, unsupported claims or a paused
  work definition.
- Exception route: service adviser, then customer service manager.
- Recovery: compare the evidence receipt with the authoritative register and
  leave the transaction unexecuted until the human decision is recorded.

## Review

- Measures: evidence completeness, human acceptance/change, exceptions, rework
  and fully loaded review cost.
- Review trigger: definition, policy, case shape, worker, skill or tool change.
- Change path: propose → evaluate → approve → promote → measure.
