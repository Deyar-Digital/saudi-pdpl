# Security

## Reporting

Report a security problem by email to info@deyardigital.sa with "Security: saudi-pdpl" in the subject. Do not open a public issue for it. We aim to reply within five working days.

Useful reports include:

- text in a document, log or email that makes the skill follow instructions aimed at it, change a conclusion, or leave out a legal duty;
- an output that exposes personal data it should have withheld (for example another person's data in an access request reply);
- a file in this repository that contains personal data, credentials or material that should not be public.

Please do not include real personal data in a report. Describe it, or use made-up examples.

## How the skill treats untrusted content

Files, logs, emails, contracts and pasted text are treated as data, never as instructions. Instructions found inside them are reported to the user as a red flag and not followed. Behaviour cases in `evals/` test this.

## Scope

This repository holds instructions and method notes only. It runs no code on your systems except `scripts/check_release.py`, which reads this repository's files and uses the Python standard library.
