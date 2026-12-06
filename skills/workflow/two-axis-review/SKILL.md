---
name: two-axis-review
description: Review on two axes: project standards and the original request. Use before approving a change.
---

# two-axis-review

## Goal
Catch both messy code and code that does not meet the request.

## When to use
Before an important commit or pull request.

## Steps
1. List files changed since the last stable point.
2. Axis 1, standards: names, function length, errors handled, secrets, added dependencies.
3. Axis 2, request: is each criterion in SPEC.md really met?
4. Rank problems: blocking, important, minor.
5. Fix only blocking ones without asking.

## Rules
- Never mix the two axes in one list.
- Cite file and line for each remark.
- Also say what is done well, in one line.

## Expected output
Two lists of remarks ranked by severity.

## Evals
See [EVALS.md](EVALS.md).
