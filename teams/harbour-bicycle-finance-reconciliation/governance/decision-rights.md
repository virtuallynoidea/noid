# Governance: Finance reconciliation

Status: fictional, non-normative authoring card  
Team: [Harbour Bicycle Finance Reconciliation](../TEAM.md)

## Decision rights

| Activity | Responsible | Accountable | Consulted or informed | Evidence |
| --- | --- | --- | --- | --- |
| Approve the refund and release the hand-off | Customer Service adviser | Customer Service adviser | Finance reviewer informed | Refund decision and hand-off reference |
| Compare the hand-off with the register | Finance reconciliation worker | Finance reviewer | Register custodian consulted for source issues | Transaction and revision compared, recommendation |
| Accept, hold or close the Finance task | Finance reviewer | Finance reviewer | Customer Service adviser informed | Finance decision, reason, and closure or next owner |
| Issue, change or withdraw a grant | Register custodian | Finance manager | Finance reviewer informed | Approved scope and effective grant state |
| Pause the worker, requalify or change its scope | Finance reviewer prepares evidence | Finance manager | Custodian consulted on access, adviser informed if cases are affected | Decision, tested version and fallback |

## Role-based access and case scope

| Eligible role | Interface and action | Scope and limits |
| --- | --- | --- |
| Finance reconciliation worker | Read permitted fields from the fictional register | One assigned transaction for reconciliation under an active read grant. |
| Finance reconciliation worker | Return a match or exception recommendation through the workflow | Output for the Finance reviewer. The worker has no write permission on the register or the Finance case. |
| Finance reviewer | Verify the permitted evidence and record the disposition in the Finance case | Assigned case under the reviewer's own access. The return message carries only the case and decision references, status and evidence request if needed. |
| Customer Service adviser | Transmit the approved hand-off | Assigned case reference, refund decision, transaction reference, amount, currency and source revision. Excludes contact details, payment details and free-text notes. |
| Register custodian | Apply or withdraw a separately approved grant | Match the approved role, action, resource and duration. Record the effective state. |

The worker's grant ends at closure, withdrawal or expiry, whichever comes
first. The register checks the caller, operation and assigned transaction
before providing evidence. If the grant is missing or inactive, the worker
stops the read and routes the case to the Finance reviewer. The manager
approves any new grant, and the custodian confirms it is effective.

See both [worked grant and decision records](../handoffs.md) and the
[identity and observability reference](../../../docs/reference/identity-and-observability.md).
Use the [expired-access example](../../../docs/reference/governed-work-review.md#worked-expired-access-receipt)
to see what the reviewer receives when the register denies a read.
