# NOID

<p align="center">
  <img src="docs/assets/noid-hero.svg" alt="NOID — Beyond agents. Governed digital work." width="100%">
</p>

<p align="center">
  <strong>Beyond agents. Governed digital work.</strong><br>
  A human-readable design language for the hybrid workforce.
</p>

<p align="center">
  Define the outcome. Bound the authority. Keep accountability human.
</p>

> **Your agent can act. Can your organisation explain why it was allowed to?**

<p align="center">
  <strong>Jump to a section</strong><br>
  <a href="#why-noid">Why NOID</a> ·
  <a href="#meet-the-smallest-useful-workforce">The demo</a> ·
  <a href="#the-monday-after-the-demo">Recovery</a> ·
  <a href="#when-the-work-crosses-teams">Between teams</a> ·
  <a href="#the-noid-framework">The framework</a> ·
  <a href="#progressive-trust-autonomy-is-earned-for-the-work">Trust</a> ·
  <a href="#the-management-layer-around-the-agent">Governance</a> ·
  <a href="#qualify-and-review-the-worker">Agent HR</a> ·
  <a href="#continuous-learning-without-uncontrolled-self-modification">Learning</a> ·
  <a href="#token-cost-is-not-agent-cost">Economics</a> ·
  <a href="#see-the-framework-as-files">Explore the files</a> ·
  <a href="docs/reference/reading-paths.md">Articles and examples</a>
</p>

A prompt can make an agent useful.  
A model can make it capable.  
Neither makes it governable, sustainable or accountable.

**NOID starts where the demo ends.**

It gives people a small, inspectable way to describe digital work before a
runtime acts: the outcome, the participants, their authority, the human-control
relationship, the evidence, the cost boundary and the path for learning and
change.

Not another orchestration engine. Not another prompt library. Not another
claim that autonomy will somehow manage itself.

NOID is the contract you can put on the table when the technology is exciting
but the accountability is still yours.

---

## Why NOID?

NOID is a name, not an acronym. It grew out of VirtuallyNoIdea's work on a
simple problem: agents are becoming easier to build, but the work around them
remains difficult to explain, govern and improve.

The name does not hide a technical expansion. It marks the public framework
and the question behind it: what must an organisation make explicit before a
digital worker acts?

See the [public language reference](docs/reference/glossary.md) for the terms
used throughout this repository.

---

## Three starting points NOID asks you to challenge

| Mistake | What it looks like | What gets missed |
| --- | --- | --- |
| **Optimise before defining the outcome** | Start with headcount reduction, token price or a list of tasks to automate | Whether the work is worth doing, who owns it and what an accepted result actually is |
| **Let the platform become the operating model** | Treat the selected vendor, model or agent framework as the AI strategy | Portability, organisational control and the ability to change direction |
| **Deploy capability without workforce discipline** | Give an agent tools and call it autonomous | Identity, authority, supervision, lifecycle, evidence, cost and controlled improvement |

These are design challenges, not a claim that every organisation behaves the
same way. The demo asks whether an agent can complete a task. NOID asks whether
the work should happen, who remains accountable, what authority is justified,
what it really costs and how it can improve without drifting beyond control.

---

## A sustainable AI operating model

NOID proposes that a sustainable digital workforce must protect more than
short-term efficiency. It must preserve the judgement, resilience and
institutional learning the organisation still needs.

<p align="center">
  <img src="docs/assets/noid-sustainable-operating-model.svg" alt="A narrow focus on autonomy, speed and token price is widened through human, economic, operational and resource dimensions to support enduring organisational capability and accepted outcomes at defensible cost." width="100%">
</p>

A sustainable digital workforce has to work across four dimensions:

| Dimension | The management question |
| --- | --- |
| **Human** | Does digital work strengthen human judgement, learning and capacity—or remove the pathway by which people develop them? |
| **Economic** | Does the route create accepted outcomes at a defensible fully loaded cost, including supervision, assurance and failure? |
| **Operational** | Can the work survive exceptions, change, incidents, unavailable dependencies and the Monday after the demo? |
| **Resource** | Are model, compute, data and infrastructure choices proportionate to the work and its consequences? |

The objective is not to maximise autonomy or minimise tokens. It is to build an
organisation that can use digital labour without surrendering accountability,
adaptability or the ability to learn.

---

### Choose the least agency that fits

NOID's design position is to select the simplest responsible allocation of
people, rules, automation, workflows and digital workers that can produce the
accepted outcome.

| If the work is… | Start with… |
| --- | --- |
| Stable, explicit and deterministic | A rule or ordinary automation |
| Multi-step but predictable | A workflow with visible checks |
| Interpretive but low consequence | A digital assistant preparing work for review |
| Variable and judgement-dependent | A bounded agent with explicit human control |
| Non-delegable, high consequence or insufficiently evidenced | Human judgement |

More agency is not automatically more advanced. It creates more possible
paths, more possible failure and more to govern.

---

## Meet the smallest useful workforce

The first NOID demo is deliberately ordinary: a fictional bicycle shop needs
to review a refund request.

| Participant | Job | Hard boundary |
| --- | --- | --- |
| **Refund reviewer** | Compares the request with a fictional policy and prepares a recommendation | Cannot issue a refund or contact the customer |
| **Evidence checker** | Challenges the recommendation and verifies that every claim has a source record | Cannot approve the recommendation or invent missing evidence |
| **Service adviser** | Reviews the evidence and makes the final decision | Remains accountable for the customer outcome |
| **Order register** | Supplies the recorded order and return state | Is the system of record—not an agent |

Two simple digital workers. One accountable human. One authoritative service.
No digital worker can complete the transaction.

That limitation is the point.

<p align="center">
  <img src="docs/assets/noid-smallest-workforce.svg" alt="The fictional refund case moves through two bounded digital workers: a refund reviewer prepares and an evidence checker challenges. An accountable service adviser makes the decision, an authoritative order register transacts only after that decision, and one evidence receipt captures the recommendation, challenge, human decision and outcome." width="100%">
</p>

### The Monday after the demo

The order reader changes. The new version needs approval, and a test lookup
can no longer verify the returned helmet. The refund reviewer holds
its recommendation, the evidence checker records the gap, and the service
adviser takes the case back. Before the workers resume this activity, the
service manager reviews fresh evidence and approves the same limited scope
for the corrected tool version.

[**Walk through the refund recovery example**](docs/reference/refund-recovery-example.md)
to see who makes each decision, what each worker may do, how the team measures
performance, and what it takes to restore authority after a change. Use the
[governed work guide](docs/reference/governed-work-review.md) to ask the same
questions of your own team.

### When the work crosses teams

At Harbour Bicycle, Customer Service owns the customer's refund decision.
Finance owns whether the transaction reconciles. The hand-off carries enough
evidence for Finance to make its own decision. Finance reads the assigned
transaction under a separate, case-bound grant and records its own outcome.

| Follow the hand-off | What Finance does |
| --- | --- |
| [Accepted hand-off](teams/harbour-bicycle-finance-reconciliation/handoffs.md#accepted-handoff) | Confirms the current transaction matches the evidence, closes its task and sends back a receipt. |
| [Held hand-off](teams/harbour-bicycle-finance-reconciliation/handoffs.md#held-handoff) | Keeps its task open when the hand-off cites an older revision and asks Customer Service for fresh evidence. |

[**See why Finance held the case**](teams/harbour-bicycle-finance-reconciliation/handoffs.md#held-handoff)
→ [Inspect the permissions](teams/harbour-bicycle-finance-reconciliation/governance/decision-rights.md#role-based-access-and-case-scope)
→ [Try it on your own hand-off](docs/reference/governed-work-review.md#try-noid-on-one-hand-off)

Start with the [Customer Service team](teams/harbour-bicycle-refund/README.md)
to see how the refund is reviewed. See the
[Finance team](teams/harbour-bicycle-finance-reconciliation/README.md) for the
receiving team's permissions and decision rights.

---

## The NOID framework

NOID describes a governed outcome as a set of readable, versioned
relationships.

<p align="center">
  <img src="docs/assets/noid-framework.svg" alt="The NOID framework connects an accepted outcome and work definition to a crew, workflow and bounded worker contribution, then carries evidence through human acceptance and governed learning. Only approved change returns to the work definition." width="100%">
</p>

The public contract is intentionally small: it exposes essential relationships
for challenge before a runtime makes them difficult to see.

### The framework becomes a repository

NOID does not publish an empty methodology and ask readers to imagine the
rest. The public proposition, contract, synthetic proof and trust surfaces are
visible as files:

<p align="center">
  <img src="docs/assets/noid-repository-map.svg" alt="The public NOID repository is organised into story, contract, proof and trust paths. Teams bind outcome-specific workers and controls, shared components expose reusable reference cards, and private prompts, rosters, memory, customer context, scoring, runtime controls and deployment topology stay outside the published tree." width="100%">
</p>

The repository brings two Harbour Bicycle teams together around a shared
body of guidance. Each has a separate outcome and decision owner.

```text
noid/
├── README.md                    # Proposition and fastest path in
├── .github/                     # Read-only CI and contribution templates
├── docs/
│   ├── concepts/                # Public design explanations
│   ├── reference/               # Trust, governance, identity, Agent HR and reading paths
│   ├── assets/                  # Original public diagrams
│   ├── decisions/               # Public-contract decisions
│   └── release/                 # Release-integrity requirements
├── spec/                        # Human-readable public contract and limits
├── schemas/                     # Normative machine-readable work shape
├── templates/                   # Non-normative public authoring cards
├── teams/                       # Outcome-specific workforce definitions
│   ├── harbour-bicycle-refund/   # Customer Service owns the refund
│   │   ├── README.md            # Team entry and executable demo
│   │   ├── work.noid.json       # Authoritative v0.1 work definition
│   │   ├── TEAM.md              # Human-readable team card
│   │   ├── workers/             # Refund reviewer and evidence checker
│   │   ├── skills/              # Team-local capability methods
│   │   ├── workflows/           # Hand-offs, gates and exceptions
│   │   └── governance/          # Decisions, grants, KPIs and development
│   └── harbour-bicycle-finance-reconciliation/
│       ├── README.md            # Finance entry point
│       ├── TEAM.md              # Receiving team and accountable owner
│       ├── workers/             # Finance reconciliation worker
│       ├── governance/          # Decisions, grants, KPIs and development
│       └── handoffs.md          # Accepted and held hand-offs with fictional receipts
├── shared/                      # Reusable, non-normative references
│   ├── workers/                 # Worker-blueprint guidance
│   ├── skills/                  # Reusable capability methods
│   ├── tools/                   # Controlled interface descriptions
│   ├── workflows/               # Reusable hand-off patterns
│   └── governance/              # Reusable control patterns
├── checks/                      # Dependency-free validation and tests
├── GOVERNANCE.md                # How the public specification changes
├── SECURITY.md                  # Reporting and enforcement boundary
├── PROVENANCE.md                # Clean-room origin and exclusions
├── LICENSE + LICENSES/          # Licence scopes and legal texts
└── CHANGELOG.md                 # Contract and candidate history
```

**Teams bind the work.** Each team names its outcome, accountable owner,
participants, authority, local components, human-control route and evidence.

Open the [Customer Service team card](teams/harbour-bicycle-refund/TEAM.md)
or the [Finance team card](teams/harbour-bicycle-finance-reconciliation/TEAM.md).
From either card, follow the worker to its scoped permissions, qualification
and development exercise. Follow the governance links for the decision
owner, how the team counts performance, and which evidence supports a change.
Then compare the [two Finance decisions](teams/harbour-bicycle-finance-reconciliation/handoffs.md)
or [try the same review on one of your own hand-offs](docs/reference/governed-work-review.md#try-noid-on-one-hand-off).

**Shared components support reuse.** A team must still bind an exact version,
owner, scope and authority. Shared never means globally trusted or silently
updated. NOID itself remains the framework through `spec/`, `schemas/` and
`templates/`; it is not duplicated inside each team.

The release-candidate wrapper, private review evidence, protected-source scans
and internal promotion controls are not part of that published tree.

### Inspectable artefacts as architecture

NOID uses readable, version-controlled artefacts as the inspectable interface
between organisational intent and changing technology. The filesystem is not
the intelligence or enforcement layer; it is where people can see purpose,
authority, capabilities, human intervention and required evidence even as
models, tools and runtimes change.

### A five-layer context model

Digital workers need enough context to do the work, but not every piece of
context the organisation owns.

| Layer | Contains | Why it exists |
| --- | --- | --- |
| **0 — Foundation** | Purpose, non-negotiables, public boundaries and operating rules | Establishes the conditions no task may silently override |
| **1 — Organisation and crew** | Shared objectives, domain context, responsibilities and team relationships | Grounds the worker in the part of the organisation it serves |
| **2 — Worker** | Identity, capability, authority, human peer and lifecycle state | Defines who is participating and under what limits |
| **3 — Work package** | Outcome, workflow, case context, permitted tools and escalation points | Supplies only what is needed for the current work |
| **4 — Evidence and learning** | Sources, decisions, exceptions, outcomes, feedback and approved changes | Makes the work reviewable and improvement governable |

Context inherits downward. Evidence travels upward. Any exception to the
declared boundary should be explicit, reviewable and temporary.

At Harbour Bicycle, the refund policy sets the rules. Customer Service and
Finance each own a part of the work. The worker's role defines its
contribution. The case supplies one assigned transaction and its read scope.
The resulting evidence records which revision was used and who decided.
Compare the [Finance reconciliation workflow](teams/harbour-bicycle-finance-reconciliation/README.md)
with its [decision receipts](teams/harbour-bicycle-finance-reconciliation/handoffs.md)
to see what stays with each team and what crosses the boundary.

---

## A small grammar for digital work

One reason agent systems become difficult to govern is that everything gets
called an agent. NOID separates the pieces.

| Object | What it is | What it is not |
| --- | --- | --- |
| **Outcome** | The accepted result the organisation is trying to produce | A task completion or model response |
| **Worker** | A human, digital worker or authoritative service with a defined responsibility | A synonym for an LLM |
| **Capability** | A stable unit of ability required by the work | A particular worker, model or product |
| **Agent** | A model-backed digital worker able to interpret context and make bounded judgements | Automatic authority to act |
| **Skill** | A reusable way to perform a defined capability | A standing permission |
| **Tool** | A controlled interface to data or an external system | Proof that the worker may use it now |
| **Workflow** | A sequence of work, hand-offs, decisions and checks | Necessarily an AI process |
| **Framework** | A reusable structure for designing, governing or evaluating work | A runtime dependency |
| **Work definition** | The versioned contract joining outcome, participants, boundaries, control, evidence and lifecycle | A production security control |
| **Metadata** | The identity, ownership, lineage, scope and state that make every object governable | Decorative documentation |

Metadata should be boring in the best possible way: stable identifiers,
version, owner, provenance, sensitivity, permitted scope, dependencies,
lifecycle state, evidence expectations and cost classification.

It is what lets a person ask not just “What can this agent do?” but “Which
version, for whom, using what, under whose authority, based on which evidence?”

---

## Five dimensions of digital-worker identity

An agent name and a system prompt are not an identity.

NOID uses five questions to make a digital worker's identity reviewable:

| Dimension | Question |
| --- | --- |
| **Purpose** | Why do I exist, and which outcome am I here to support? |
| **Capability** | What can I demonstrably do, and under which conditions? |
| **Authority** | What may I do, what must I never do and which tools may I use? |
| **Relationships** | Who owns the outcome, who reviews my work and where does escalation go? |
| **Operating state** | Which version am I, what evidence supports my use, what is my lifecycle state and where does my trust apply? |

At runtime the platform authenticates the workload. The tool checks that
identity against the action, resource and current grant. The accountable
reviewer has a separately verified identity. The
[identity and observability guide](docs/reference/identity-and-observability.md)
follows these records through one Finance transaction.

---

## Progressive trust: autonomy is earned for the work

Authentication answers whether a worker is recognised. Access answers whether
it can reach a system. Neither answers whether it should act on this task now.

Within NOID's proposed model, three ideas answer different questions:

| Concept | The question it answers |
| --- | --- |
| **Confidence** | How likely is successful and safe performance on this task under current conditions? |
| **Trust** | What reliance has this worker earned for this capability and context over time? |
| **Assurance** | Which controls and verified evidence make that confidence and trust defensible? |

### Capability is not operational eligibility

A capable worker is not automatically eligible to act. NOID separates four
questions that are often collapsed into one:

| Question | What must be established |
| --- | --- |
| **Can it?** | The worker and current version can perform this class of work |
| **May it?** | Authority covers this exact action, data, system and moment |
| **Should it now?** | Current context, evidence, controls, human fallback and recovery are adequate |
| **Did it succeed?** | The accountable route accepted the outcome and its consequences |

<p align="center">
  <img src="docs/assets/noid-right-to-act.svg" alt="The right to act: identity, authority, capability and current conditions must pass before confidence, trust and assurance inform a proceed, supervise, reroute or block decision." width="100%">
</p>

> **A score can inform a decision. It can never manufacture authority.**

Delegation is the resulting decision: whether this worker may perform this
work now, with this human-control pattern. A confidence estimate cannot
override authority, safety or a non-delegable human decision.

NOID treats trust as:

- **scoped** to a capability, outcome and operating context;
- **evidenced** by observed work rather than declared confidence;
- **revisable** when the worker, model, tool, policy or environment changes;
- **revocable** when evidence weakens or risk rises; and
- **non-transitive** across workers, tools and tasks.

Trust can narrow after change, drift or weaker conditions; fall rapidly after
a serious incident or evidence failure; be suspended while investigated; and
expire when the supporting evidence becomes stale. A large number of easy
successes should not average away a small number of severe failures.

More autonomy should require better evidence, not merely more time or a more
capable model. A worker that has not earned reliance gets more supervision—not
more freedom.

The [held Finance hand-off](teams/harbour-bicycle-finance-reconciliation/handoffs.md#held-handoff)
shows why these checks are separate. Finance has permission to read the
transaction, and the amount matches. The hand-off cites an older revision,
so the reviewer holds reconciliation. Under the same permission model,
current evidence supports the [accepted hand-off](teams/harbour-bicycle-finance-reconciliation/handoffs.md#accepted-handoff).
The [enterprise trust guide](docs/reference/enterprise-trust.md) applies
confidence, trust and assurance to both receipts.

---

## Human-agent collaboration

NOID does not treat the human as an approval button at the end of a machine
process.

A useful human-control relationship gives the person context, time and
evidence before the decision; the right to question, redirect, override or
stop the work; and a record separating the worker's proposal from the human's
decision.

The public escalation pattern is deliberately role-based:

```text
Digital worker → Workforce lead → Human peer → Accountable owner
```

The exact people and systems will differ by organisation. The important thing
is that escalation ends with an accountable human authority; it does not loop
forever among agents.

### Crews, not swarms

A crew is an outcome-oriented team of people, digital workers and authoritative
services. It shares a purpose, a bounded context and clear hand-offs.

The inheritance pattern is simple:

```text
Organisation → Domain → Crew → Worker → Engagement
```

The crew layer gives participants a shared outcome, scopes context to the work,
makes hand-offs visible and creates a home for team-level ownership, review and
learning. It turns a collection of agents into a workforce people can reason
about.

---

## The management layer around the agent

| Discipline | The question NOID forces into the open |
| --- | --- |
| **Governance** | Who owns the outcome and which decisions cannot be delegated? |
| **Security** | What is the least authority required, and how is it stopped or revoked? |
| **Trust and assurance** | What evidence justifies reliance on this worker for this work now? |
| **Digital Worker Lifecycle — Agent HR** | How is the worker introduced, evaluated, changed, suspended and retired? |
| **Operations** | Who sees exceptions, handles failure and keeps authoritative records reconciled? |
| **Evidence** | What record makes the outcome explainable, reviewable and recoverable? |
| **Continuous improvement** | How does feedback become an approved change rather than live drift? |
| **Economics** | What does the accepted outcome cost after supervision, controls and failure are included? |

One file does not solve these disciplines. Governance still defines decision
rights; security enforces least privilege; connected systems implement stop
paths; and accountable people operate and recover the service.

At Harbour Bicycle, the adviser decides the refund. The Finance reviewer
closes reconciliation. The Finance manager approves read scope and the
register custodian applies or withdraws it. Follow the
[decision-rights guide](docs/reference/governance-and-decision-rights.md)
for the owners, records and point-of-action checks behind those decisions.

### Security includes recovery

A secure digital workforce must be able to prevent, detect, contain, revoke,
hand back, reconcile and recover—not merely authenticate an agent and restrict
its tools. Consequential work needs a reachable human or manual route and a
tested way to stop, roll back or restore service.

```text
Observe → detect exception → contain → hand back → reconcile → recover → review
```

NOID describes the relationship and evidence. The connected runtime remains
responsible for implementing and testing the controls.

### Three lifecycles must remain aligned

The operating model, the digital worker and the capability or change each move
through a separate lifecycle. Approval in one lane does not silently qualify
the other two.

<p align="center">
  <img src="docs/assets/noid-three-lifecycles.svg" alt="Three parallel lifecycles for the operating model, digital worker and capability or change. A green light in one lifecycle does not open the other two." width="100%">
</p>

An approved framework does not certify a worker. A trusted worker does not
automatically qualify a changed capability. A successful evaluation does not
prove a live outcome.

### Qualify and review the worker

[Agent HR: The Lifecycle of a Digital Worker](https://virtuallynoidea.com/writing/agent-hr-the-lifecycle-of-a-digital-worker/)
asks what work you would hand over, what evidence supports that decision and
who takes over if the worker stops. The
[Harbour Bicycle qualification cards](docs/reference/agent-hr-qualification.md)
link to the worked reviews in all three worker cards. Customer Service
requalifies the affected roles after a tool change. Finance keeps its
existing scope after correctly identifying stale
evidence. Use the [blank card](docs/reference/worker-qualification-card.md) to
record the reviewed version, scope, evidence, hand-back owner and next review.

---

## Continuous learning without uncontrolled self-modification

NOID treats learning as a governed change process, not permission for a worker
to rewrite itself in production.

<p align="center">
  <img src="docs/assets/noid-governed-learning.svg" alt="Governed learning moves evidence through observation, challenge, a scoped change proposal and bounded evaluation. A human gate approves or rejects controlled promotion; measured outcomes determine whether knowledge is retained or the change is rolled back." width="100%">
</p>

**Self-improving should never mean self-authorising.**

Feedback can create a change proposal. It should not silently rewrite the live
worker. Learning, evaluation, approval, release and proof of improvement are
different states and should leave different evidence.

A useful local lesson becomes organisational knowledge only after evaluation,
approval, controlled promotion and remeasurement.

See the [refund team's recovery and follow-up](teams/harbour-bicycle-refund/governance/performance-and-development.md#development-record)
and the [Finance team's proposed change](teams/harbour-bicycle-finance-reconciliation/governance/performance-and-development.md#development-record).
One records a same-scope return to work and a pending measurement. The other
shows an improvement proposal awaiting evaluation.

---

## Model choice, memory and portability

### The model is a resource, not the worker's identity

Model choice follows the work: capability, data sensitivity, residency,
context, latency, cost, availability and assurance. The work definition should
remain stable enough to change model or runtime without rebuilding the
accountability relationship from scratch.

### Memory is governed organisational context

Memory is not one ever-growing conversation log. NOID separates:

- current work and temporary context;
- events, decisions and outcome history; and
- approved knowledge that remains valid until reviewed or superseded.

Each memory needs scope, provenance, access, retention and a correction path.

### Portability is separation, not a slogan

NOID separates a stable work contract from the adapter that interprets or
enforces it in a particular runtime.

Portability is a design objective: preserve intent, identity, authority,
evidence and lifecycle when the platform changes—not a claim that every
feature works identically everywhere.

---

## Execution is not closure

A tool can return success while the wrong record changed, required evidence is
missing, recovery remains open or the customer outcome is unresolved.

<p align="center">
  <img src="docs/assets/noid-outcome-closure.svg" alt="The API returned 200, but the governed outcome chain continues from technical result through evidence, reconciliation, acceptance, consequence and learning." width="100%">
</p>

NOID therefore distinguishes action, technical result and closure. Work closes
only when the accountable route can reconcile the evidence, determine the
outcome and preserve any unresolved exception, recovery or consequence.

---

## Measure accepted outcomes, not agent activity

NOID's measurement position is to follow work from intent through acceptance
and later consequences, rather than treating agent activity as value.

| Measure | Why it matters |
| --- | --- |
| **Outcome acceptance** | Shows whether the accountable route accepted the result |
| **Quality and rework** | Exposes plausible-looking output that creates more work |
| **Evidence completeness** | Shows whether the result can be challenged and reconstructed |
| **Intervention and exceptions** | Reveals where supervision and recovery capacity are consumed |
| **Latency and capacity** | Shows whether the route works at the required pace and volume |
| **Risk and incidents** | Captures consequences rather than only successful completions |
| **Value and fully loaded cost** | Tests whether the complete human-digital route is worthwhile |

The evidence receipt connects the definition, worker result, human decision
and accepted outcome so that trust, economics and learning can examine the same
record.

The [worked Finance trace](docs/reference/identity-and-observability.md#reconstruct-the-finance-hold)
links intake, the grant check, the source revision and the human decision.
It also gives a reviewer a starting point for spotting missing evidence:
an empty queue, a failed read and an unavailable signal call for different
responses.

### Performance has an address

Digital performance should be reviewed for a specific worker, capability,
version, scope, operating context and risk class—not as one universal agent
rating. The performance record should include acceptance, quality, rework,
exceptions, intervention, evidence, incidents, recovery, cost, drift and human
impact.

For supervisory capacity, measure **active decisions, exceptions and
consequential scopes per supervisor**—not simply agents per human. See
[Trust has an address](docs/concepts/worker-identity-trust-and-control.md#trust-and-performance-have-an-address)
for the deeper public view.

---

## Token cost is not agent cost

Token price is useful consumption data. NOID proposes a broader management
lens for evaluating the route to an accepted outcome:

```text
Fully loaded digital-work cost
  = model + compute + tools + data
  + platform + orchestration + observability
  + design + evaluation + controlled change
  + identity + security + governance + assurance
  + human supervision + approval + exception handling
  + incident + recovery + reconciliation + rework
  + shared operations + continuous improvement
```

A multi-worker route must also include orchestration, duplicated context,
handoff loss, delegation checks, correlated failure and the human capacity
needed to supervise exceptions.

The proposed unit of comparison is:

> **Fully loaded cost per accepted outcome—considered with quality, risk,
> latency, capacity and value.**

This is a design proposition, not a validated pricing standard. Tokens,
licences, API calls and infrastructure are inputs; the organisation must still
define acceptance, value and the controls required to rely on the result.

---

## Where this fits

NOID stands on its own. A reader does not need a private repository or product
implementation to understand or use its public contract.

| Surface | Role | Public boundary |
| --- | --- | --- |
| **VirtuallyNoIdea** | Benjamin Johnson's workshop, operator and publishing identity | Accountable origin, not a certification body |
| **Digital Workforce Management** | The open management discipline for mixed human, digital-worker and service workforces | NOID offers one way to practise it; no claim of exclusive ownership |
| **NOID** | The open framework, public design language, small work contract and synthetic proof surface | This clean-room repository |
| **Seven pillars** | The proposed operating-model structure around governance, economics, lifecycle, operations, learning and assurance | Proposition-level concepts; private control mechanics remain out |
| **DWOS** | The platform-neutral system concept an organisation could operate around the workforce | A concept, not a product delivered by this repository |
| **Primitives** | A separate VNI product and implementation direction | Not required by NOID; no private catalogue, schema or implementation is copied here |
| **[Beyond Agents](https://virtuallynoidea.com/writing/beyond-agents-why-your-ai-strategy-needs-an-operating-system/)** | The VNI thought-leadership stream developing the wider operating-model argument | The case for managing sustained digital work |

The article explains why an organisation needs an operating model when
software takes on sustained responsibility. NOID makes one piece of that
model inspectable at a time: the outcome, delegated authority, human
decisions and required evidence. The operating organisation owns those
decisions. Its [connected systems](spec/runtime-boundary.md) enforce them and
record what happened. The [article-to-example map](docs/reference/reading-paths.md)
connects the published series to the work definitions, hand-offs and cards
that let readers try the ideas.

---

## What NOID chooses to make explicit

| Typical agent starting point | NOID starting point |
| --- | --- |
| Choose a model and give it a task | Define the accepted outcome and accountable owner |
| Express the agent in runtime-specific code | Express the work contract in readable, versioned artefacts |
| Treat tool access as permission | Separate capability, access and authority |
| Add human approval near the end | Design review, intervention and stop from the beginning |
| Measure responses and token spend | Measure accepted outcomes, evidence, risk and fully loaded cost |
| Improve the prompt in place | Evaluate, approve, promote and remeasure a controlled change |
| Bind identity to one provider | Keep identity and work intent separate from model and runtime |

NOID is not competing to be the fastest way to launch an agent.

It is trying to make the work clear enough that an organisation can decide
whether the agent should be launched at all.

---

## See the framework as files

The public repository shown earlier is organised as four reader paths rather
than one giant agent configuration:

```text
Story       → README and public concepts
Contract    → specification and one machine-readable work schema
Proof       → executable refund demo and worked cross-team hand-offs
Trust       → limits, governance, security, provenance and validation
```

The framework section above shows the folders for both teams and their
shared references. The links below take you into the files.

Start with the [repository map](docs/reference/repository-map.md), inspect the
[framework object model](docs/concepts/framework-and-object-model.md), open the
[worker anatomy](docs/reference/worker-anatomy.md), then compare the
[blank templates](templates/) with the
[refund team](teams/harbour-bicycle-refund/) and its
[shared public components](shared/). Use the
[Finance hand-offs](teams/harbour-bicycle-finance-reconciliation/handoffs.md)
to challenge the evidence and decision rights at the team boundary.

The cards are not prompts, live configuration or additional authority. For
NOID `0.1`, `work.noid.json` remains the only machine-readable work contract.

---

## Try the public contract

NOID `0.1` contains one synthetic two-worker demo, one work
definition, one small schema and dependency-free validation.

```sh
python3 -B checks/validate.py
python3 -B teams/harbour-bicycle-refund/run_demo.py
python3 -B -m unittest checks/test_validate.py
```

Passing structural validation means the work definition has the declared
shape. It does **not** mean the work is safe, approved, compliant, economical
or implemented.

That distinction is a feature.

---

## What stays out

NOID publishes the questions, public vocabulary, contract and synthetic proof
surface—not anyone's production machinery.

The public repository does not include:

- a runtime or orchestration engine;
- private prompts, memory, agent rosters or organisation context;
- scoring algorithms, trust thresholds or decision policies;
- customer examples, employer material or operating evidence;
- production security controls, credentials or deployment topology;
- model-provider claims or private routing rules;
- pricing, cost assumptions or an unvalidated agent-hour standard; or
- claims that a structurally valid file is safe to execute.

---

## Honest status

NOID `0.1` is an early, deliberately small framework—not a certification
scheme, security product, runtime or industry standard. Its structural
validator and fictional demo check the declared public shape; they do not
prove safe operation, compliance or economic value.

See the [changelog](CHANGELOG.md) for the work contract's history.

---

## Licence and attribution

Software, schemas and machine-readable team material use Apache-2.0.
Documentation, templates, diagrams and original artwork use CC BY 4.0. See the
exact scopes, terms and attribution in [`LICENSE`](LICENSE).

---

## The question to take away

> **If an AI system performs work in your organisation tomorrow, what will you
> wish you had made explicit today?**

Start there.

Then define the outcome, the identity, the authority, the human-control
relationship, the evidence, the economics and the learning path before the
system acts.

<p align="center">
  <strong>NOID</strong><br>
  Beyond agents. Governed digital work.<br>
  <sub>Benjamin Johnson · VirtuallyNoIdea · Sydney, Australia</sub>
</p>
