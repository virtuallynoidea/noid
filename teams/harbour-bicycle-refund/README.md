# Team: Harbour Bicycle refund review

Status: fictional, non-normative public example

This team shows the smallest useful NOID workforce:

1. `refund-reviewer` prepares a recommendation from the supplied case records.
2. `evidence-checker` challenges the recommendation and verifies its evidence.
3. A service adviser remains responsible for the final decision.
4. The order register remains the authoritative transaction service.

Neither digital worker can issue a refund, alter an order or contact a
customer.

Start at the [team card](TEAM.md) for the worker cards, decision rights,
role-based permissions, KPI scorecard and development record.

## Follow the team after a change

[The refund recovery walkthrough](../../docs/reference/refund-recovery-example.md)
follows the same team when a tool update
removes evidence the workers depend on. It includes a decision-rights
matrix, scoped tool permissions, performance measures and a worked return
to service. The example uses illustrative records alongside the existing
work definition and executable simulation.

## Hand off to Finance

After the service adviser owns and records the customer decision,
[Finance Reconciliation](../harbour-bicycle-finance-reconciliation/README.md)
decides whether the transaction matches its register evidence. Follow the
[accepted hand-off](../harbour-bicycle-finance-reconciliation/handoffs.md#accepted-handoff)
or the
[held hand-off](../harbour-bicycle-finance-reconciliation/handoffs.md#held-handoff).

## Run

From the repository root:

```sh
python3 -B checks/validate.py
python3 -B teams/harbour-bicycle-refund/run_demo.py
```

The script makes no model, network or production-system call. It reads a
fictional case, simulates two bounded worker steps and emits an evidence
receipt requiring a human decision.

The files are deliberately small:

- `work.noid.json` defines the governed outcome and participants;
- `case.json` is a fictional case;
- `run_demo.py` is a transparent simulation; and
- `expected-output.json` is the expected evidence receipt;
- `TEAM.md` describes the outcome, accountable owner and participants;
- `workers/`, `skills/`, `workflows/` and `governance/` make the team-local
  responsibilities, hand-offs and decision rights inspectable; and
- [`../../shared/`](../../shared/) contains reusable public-safe cards referenced
  by this team.

The team cards are explanatory and non-normative. They do not add authority or
runtime configuration. If a card conflicts with `work.noid.json`, the work
definition wins.

```text
teams/harbour-bicycle-refund/
├── README.md
├── TEAM.md
├── work.noid.json
├── case.json
├── run_demo.py
├── expected-output.json
├── workers/
│   ├── refund-reviewer.md
│   └── evidence-checker.md
├── skills/
│   └── evidence-challenge.md
├── workflows/
│   └── refund-review.md
└── governance/
    ├── decision-rights.md
    └── performance-and-development.md
```

The team references the shared `policy-comparison` skill and
`fictional-record-reader` tool. Reuse does not grant authority: the work
definition and team cards still bind the owner, permitted scope, prohibitions,
human decision and evidence for this outcome.

This demonstrates contract use, not runtime enforcement or production safety.
