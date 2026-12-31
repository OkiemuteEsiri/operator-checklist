# Methodology and trust boundaries

## Assessment objective

A scheduled exercise must not begin merely because an operator has a ticket. Approval validity, scope, safety checks and abort signals must all be examined. The result is a planning checklist, not permission to execute a test.

## Input contract

Authorization contains reference, start/end timestamps and a list of approved synthetic scenario labels. Requested labels, evaluation time, stop state and safety-control evidence are separately recorded.

See the exact worked example in `data/synthetic.json`. Object fields are explicit; unknown fields, invalid enumerations, duplicate IDs and malformed values are rejected. The CLI accepts at most 2 MB of local JSON. The output is deterministic and has no external data dependencies.

## Evaluation and revalidation

A fixed synthetic evaluation timestamp is compared with the authorized window. Every mandatory control must exist, pass and have a distinct evidence reference. Any active stop flag, expired approval, out-of-scope exercise label, or missing control produces a no-go result. This utility performs no operational actions.

1. Review the fictional input and run the CLI.
2. Compare the output to the committed example.
3. Change one synthetic control or evidence state and rerun the documented tests.
4. Review remaining gaps with an authorized human owner; record independent verification evidence where applicable.

## Trust boundaries and limitations

- Inputs are local, synthetic data; no network connections, shell commands, deployment or live tests.
- The analysis checks modeled assertions and cannot establish whether a real approval, control, evidence file or remediation is valid.
- IDs are intentionally fictional labels, not sensitive personal data.
- The generated sample is illustrative, not a claim about a real employer or engagement.
- The CLI prints results to stdout; do not enter real credentials or client evidence.
