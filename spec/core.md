# NOID core specification

Version: `0.1`  
Status: early public specification

## 1. Purpose

A NOID work definition is a portable description of governed digital work. It
records enough information for a person to understand the intended outcome,
accountability, participants, boundaries, human control, evidence and review
expectation.

The document is descriptive. It does not grant authority or prove that a
runtime enforces what it declares.

## 2. Design principles

1. **Outcome before technology.** Describe the result before selecting the
   participant that will produce it.
2. **Accountability remains human.** Name the human role that owns the work.
3. **Capability is not authority.** State permitted and prohibited actions
   separately from participant capabilities.
4. **Use the least agency that fits.** Prefer the simplest responsible
   allocation of people, digital workers and services.
5. **Human control is explicit.** State when and how a person can review,
   intervene or stop the work.
6. **Evidence is designed in.** Describe the records needed to review the
   outcome; do not assume that ordinary logs are sufficient.
7. **Definitions expire.** Every active definition has a review trigger or
   review date.

## 3. Document shape

The machine-readable representation is a JSON object with the following
top-level properties.

| Property | Purpose |
| --- | --- |
| `noid_version` | Identifies the public contract version. |
| `id` | Gives the definition a stable, locally meaningful identifier. |
| `name` | Provides a short human-readable name. |
| `purpose` | Explains why the work exists. |
| `outcome` | Describes the intended result and how a person recognises acceptance. |
| `accountability` | Names the human role accountable for the work and its final decision. |
| `participants` | Lists the people, digital workers and authoritative services involved. |
| `boundaries` | States what is permitted and prohibited. |
| `human_control` | Explains review, intervention and stop paths. |
| `evidence` | Lists the records expected from the work. |
| `lifecycle` | Records current use state and the next review. |
| `limitations` | States known limitations or assumptions. |

The normative structural constraints for this version are in
`schemas/noid-work.schema.json`.

## 4. Participants

Each participant has an `id`, `type`, `role` and `responsibility`.

The public participant types are:

- `human` — a person or accountable human role;
- `digital-worker` — software performing bounded work; and
- `authoritative-service` — a system of record or deterministic service whose
  response is authoritative for the declared purpose.

The type describes the participant's place in the work. It does not confer
legal status, trust or authority.

## 5. Boundaries

The `boundaries` object contains:

- `permitted` — actions the work definition anticipates;
- `prohibited` — actions expressly outside the definition; and
- `inputs` — information or events the work may use.

A NOID document is incomplete if it states permitted actions without at least
one prohibited action. This deliberately forces the author to express a limit.

## 6. Human control

The `human_control` object describes:

- `review` — when a person reviews the work;
- `intervention` — how a person can change or contain it; and
- `stop` — how the work can be prevented from continuing.

These are descriptions for designers and reviewers. Connected systems must
implement and test their own controls.

## 7. Evidence

Each evidence entry names a record and explains why it is needed. Examples
include the source used for a recommendation, the decision made by an
accountable person, the action accepted by a system of record and the outcome
observed afterwards.

NOID does not prescribe a private evidence format or imply that the evidence
is trustworthy merely because it is listed.

## 8. Lifecycle

The public lifecycle states are intentionally modest:

- `proposed` — being designed or reviewed;
- `usable` — approved by its owner for the declared local purpose;
- `paused` — temporarily unavailable for new work; and
- `withdrawn` — no longer intended for use.

`usable` is a local declaration. It is not NOID certification or proof of safe
operation.

## 9. Conformance

A document is structurally conformant with NOID `0.1` when it validates against
the public schema. Structural conformance means only that required fields and
types are present.

It does not establish:

- the truth of a statement;
- the adequacy of a control;
- the quality of an outcome;
- runtime enforcement;
- security, legal or regulatory compliance; or
- fitness for a particular use.
