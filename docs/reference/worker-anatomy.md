# Anatomy of a governed digital worker

Status: non-normative NOID `0.1` guidance

An agent name and prompt are not enough to explain a digital worker. A useful
public card should make the following relationships inspectable.

| Area | What the card should show |
| --- | --- |
| Identity | Stable identifier, readable name and version |
| Purpose | Why the worker exists and which outcome it supports |
| Capability | What it can demonstrably do and under which conditions |
| Skills | Reusable methods it may call while performing the work |
| Tools | Controlled interfaces it may need—not standing authority to use them |
| Authority | Permitted actions, prohibitions and non-delegable decisions |
| Relationships | Accountable owner, human peer, collaborating workers and escalation |
| Context | The minimum organisation, team and work-package context required |
| Evidence | Inputs, outputs, sources, decisions and records that must survive |
| Operating state | Lifecycle state, review trigger and scope of earned trust |
| Economics | Cost class, budget boundary or measurement expectation |

```text
Worker
├── supports → Outcome
├── demonstrates → Capability
├── may use → Skills
├── may request → Tools
├── is bounded by → Authority + prohibitions
├── collaborates through → Team + workflow
├── produces → Evidence
└── changes through → Review + controlled promotion
```

## What the card must not contain

The v0.1 public card is not a home for credentials, private prompts, production
memory, hidden reasoning, customer context, model-provider secrets or
unreviewed operational data.

Use [`templates/WORKER.template.md`](../../templates/WORKER.template.md) for a
blank card and compare it with the two fictional workers in the
[`harbour-bicycle-refund` team](../../teams/harbour-bicycle-refund/).
