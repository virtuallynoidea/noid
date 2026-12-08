# Identity and observability for governed work

Start with one consequential hand-off. Make it possible for a reviewer to
reconstruct who acted, which authority applied, what the source returned
and who accepted or held the result.

## Record the role and authenticate the workload

| Layer | Harbour Bicycle example | Where to implement it |
| --- | --- | --- |
| Worker and version | `finance-reconciliation-worker` at `finance-reconciliation-r1`, owned by Finance | Register the stable ID, owner and reviewed configuration. Link it to the qualification card. |
| Running identity | The Finance runner presents a distinct workload identity in the applicable environment | Bind the deployment to an identity issued by the platform. Give it a scoped, short-lived credential and record the authenticated principal. Use the registered version from trusted deployment metadata. |
| Authority for this action | Grant `FG-1043` permits reading only `fictional-refund-1043` for reconciliation | The tool or trusted enforcement point checks the caller, scope, expiry and current grant state before the operation. The register custodian can revoke access when the case or remit changes. |
| Accountable human | The Finance reviewer holds the case in `FIN-1043-1` | Verify the reviewer independently through the normal human identity and approval route. Attribute the human decision separately from the worker recommendation. |

Use your platform's workload identity or service identity capability. In a
distributed setup [SPIFFE](https://spiffe.io/docs/latest/spiffe-about/overview/)
is one example of a standard for workload identity. The tool still needs a
local authorisation decision. A NOID ID is a reference in the work records.
An incoming hand-off conveys evidence about the work. The recipient uses
its own identity and grant when reading the register.

Before use, verify that the intended read succeeds and that a different case,
a withdrawn grant and a prohibited write are refused in an authorised test
environment. Repeat for affected actions after a material change. Keep the
test evidence tied to the revision and scope it actually covered.

## Capture events where decisions happen

| Source | Minimum event | Why it matters |
| --- | --- | --- |
| Work queue or intake | Work item received, assigned, handed back or timed out | Shows whether work arrived and reached someone able to act |
| Tool or enforcement point | Authenticated worker and version, grant reference, operation and resource reference, allow or deny, reason and time | Shows what the control actually evaluated |
| Authoritative service | Operation result, evidence reference and revision | Distinguishes a successful read from evidence suitable for acceptance |
| Receiving team | Recommendation, accountable reviewer, decision, rationale and next owner or closure | Preserves the trust decision and the follow-up obligation |

Link events using the work item and hand-off references, plus a run or trace
identifier where available. Retain a separate authoritative decision or audit
record for consequential events so trace sampling does not erase them.
Emit references and outcome codes. Keep credentials, prompts, raw customer
data and full tool payloads out of routine telemetry. Set access and retention
with the evidence owner. [OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/)
is a reference for using traces, metrics and logs together.

## Reconstruct the Finance hold

| Time | Evidence in the fictional record |
| --- | --- |
| 10:20 | Finance receives `HO-1043-1` for `fictional-return-002`. The hand-off cites transaction revision 4. |
| 10:26 | The register checks the Finance worker and grant `FG-1043` for the assigned read. The result returns revision 5. The worker flags the mismatch. |
| 10:28 | A separate human decision `FIN-1043-1` records the hold. Finance requests fresh evidence and the Customer Service adviser owns the response. |

Use the [worked hand-off](../../teams/harbour-bicycle-finance-reconciliation/handoffs.md#held-handoff)
to trace those records. A missing receipt is an evidence gap. A successful
read cannot fill it.

## Give the signals an owner

Review the proportion of incoming cases with a final disposition or a named
next owner. Track access denials, overdue hand-offs, missing decision receipts
and first-pass acceptance separately. Use counts and denominators by
comparable work type and version. Keep three queue states visible: no work
arrived, work arrived and processing failed, or telemetry is unavailable.
Investigate missing evidence with the service owner before treating silence
as healthy operation.

Start with one case that closes, one that is held on evidence and one denied
action. Have someone who did not build the worker reconstruct what happened
from the retained records. Use what they cannot answer to improve coverage.
