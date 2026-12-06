# Evals: build-in-slices

Run with a realistic project and check every line.

## Pass criteria
- The agent performs step 1: Take the first unchecked step.
- The agent performs step 2: Announce what you will do in two lines.
- The agent performs step 3: Make the smallest change that achieves it (use simple-tdd when possible).
- The agent performs step 4: Run checks: tests, types, a real launch.
- The agent performs step 5: Check the box and make a short commit.
- The agent performs step 6: Move on only if everything is green.

## Rule checks
- Never two steps at once.
- If a check fails twice, use diagnose-a-bug.
- Do not edit STEPS.md without saying so.

## Output check
- The final answer contains: Checked step, commit, check results.
