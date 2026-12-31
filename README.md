# Red Team Operator Safety Checklist and Stop-Gate Validator

Checks an offline exercise handover against time-bound approvals, required safeguards and an explicit stop condition.

## Problem and scope

A scheduled exercise must not begin merely because an operator has a ticket. Approval validity, scope, safety checks and abort signals must all be examined. The result is a planning checklist, not permission to execute a test.

## What the project demonstrates

A fixed synthetic evaluation timestamp is compared with the authorized window. Every mandatory control must exist, pass and have a distinct evidence reference. Any active stop flag, expired approval, out-of-scope exercise label, or missing control produces a no-go result. This utility performs no operational actions.

## Architecture

```text
Invented local JSON fixture -> strict schema validation -> assessment logic -> deterministic JSON report
                                  |                           |
                                  +------ unit tests ---------+
```

- `src/analysis.py`: domain-specific assessment.
- `src/core.py`: shared fail-closed validation of strings, identities, structures and timestamps.
- `src/cli.py`: bounded local JSON ingestion and deterministic reporting.
- `data/synthetic.json`: reproducible invented scenario.
- `reports/example-output.json`: actual output generated from the fixture.
- `tests/test_analysis.py`: positive, negative, and boundary tests.
- `docs/methodology.md`: input contract, limitations and revalidation.
- `.github/workflows/ci.yml`: least-privilege checks with pinned action commits.

## Run locally

Requires Python 3.12+, no third-party packages or network access.

```bash
python -m unittest discover -s tests -v
python -m src.cli data/synthetic.json
```

The CLI exits 2 on invalid input. A successful assessment does not imply that every control passes; inspect the JSON result. This is an offline engineering demonstration, not production penetration testing.

## Method and limitations

See [methodology](docs/methodology.md) and the [generated sample report](reports/example-output.json). All evidence is fictional; no employer/customer data or live targets are included. Validation of the input is not validation of the real world. Authorization decisions, real evidence and risk acceptance remain human responsibilities.
