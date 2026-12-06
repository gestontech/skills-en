# Evals: two-axis-review

Run with a realistic project and check every line.

## Pass criteria
- The agent performs step 1: List files changed since the last stable point.
- The agent performs step 2: Axis 1, standards: names, function length, errors handled, secrets, added dependencies.
- The agent performs step 3: Axis 2, request: is each criterion in SPEC.md really met?
- The agent performs step 4: Rank problems: blocking, important, minor.
- The agent performs step 5: Fix only blocking ones without asking.

## Rule checks
- Never mix the two axes in one list.
- Cite file and line for each remark.
- Also say what is done well, in one line.

## Output check
- The final answer contains: Two lists of remarks ranked by severity.
