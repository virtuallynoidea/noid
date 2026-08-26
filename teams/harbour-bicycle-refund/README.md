# Team: Harbour Bicycle refund review

Status: fictional, non-normative public example

This team shows the smallest useful NOID workforce:

1. `refund-reviewer` prepares a recommendation from the supplied case records.
2. `evidence-checker` challenges the recommendation and verifies its evidence.
3. A service adviser remains responsible for the final decision.
4. The order register remains the authoritative transaction service.

Neither digital worker can issue a refund, alter an order or contact a
customer.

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
    └── decision-rights.md
```

The team references the shared `policy-comparison` skill and
`fictional-record-reader` tool. Reuse does not grant authority: the work
definition and team cards still bind the owner, permitted scope, prohibitions,
human decision and evidence for this outcome.

This demonstrates contract use, not runtime enforcement or production safety.
