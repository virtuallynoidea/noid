# Repository map

Version: `0.1`  
Status: explanatory NOID `0.1` material

NOID separates the reader story, the public contract, synthetic proof and
release trust surfaces. The separation helps a reader understand what a file
can establish—and what it cannot.

```text
noid/
├── README.md                    # Proposition and fastest path in
├── .github/                     # Read-only CI and contribution templates
├── docs/
│   ├── concepts/                # High-level public design explanations
│   ├── reference/               # Glossary, object and repository maps
│   ├── assets/                  # Original public visuals
│   ├── decisions/               # Decisions about the public contract
│   └── release/                 # Release-integrity requirements
├── spec/                        # Human-readable public contract and limits
├── schemas/                     # Normative machine-readable work shape
├── templates/                   # Non-normative public authoring cards
├── teams/                       # Outcome-specific work and participants
│   ├── harbour-bicycle-refund/  # Refund team and runnable demo
│   └── harbour-bicycle-finance-reconciliation/ # Finance team, controls and worked hand-offs
├── shared/                      # Reusable, non-normative reference cards
│   ├── workers/
│   ├── skills/
│   ├── tools/
│   ├── workflows/
│   └── governance/
├── checks/                      # Dependency-free validation and tests
├── LICENSE + LICENSES/          # Licence scopes and complete legal texts
├── GOVERNANCE.md                # How the public specification changes
├── SECURITY.md                  # Reporting and enforcement boundary
├── PROVENANCE.md                # Clean-room origin and protected boundary
├── CONTRIBUTING.md              # Rights-safe contribution rules
└── CHANGELOG.md                 # Contract and candidate history
```

## Which file is authoritative?

For NOID `0.1`:

1. `schemas/noid-work.schema.json` defines structural validity.
2. `spec/core.md` explains the intended public meaning.
3. A team's `work.noid.json` is the authoritative definition for that piece of
   work.
4. Team and object cards are explanatory projections. They must not silently
   widen the work definition.
5. Runtime enforcement, identity systems and permissions remain the connected
   system's responsibility.

If an explanatory card conflicts with `work.noid.json`, the work definition
wins and the card must be corrected.

Team-local files describe an outcome, owner, participants, authority and
evidence. The [refund team](../../teams/harbour-bicycle-refund/README.md)
has a v0.1 work definition. The
[Finance team](../../teams/harbour-bicycle-finance-reconciliation/README.md)
uses explanatory records to show how evidence crosses the team boundary.
Both teams start at `TEAM.md`. Follow `workers/` for role, authority and
qualification. Follow `governance/decision-rights.md` for decision ownership
and scoped permissions and `governance/performance-and-development.md` for
the KPI definitions and a worked improvement record.
Shared files describe reusable references; they do not carry standing access,
trust or permission from one team to another.

## What is deliberately absent?

The tree contains no public private-agent roster, system prompts, memory store,
customer context, deployment topology, model routing, trust algorithm or
runtime adapter. A visible folder structure is not evidence that a production
control exists.
