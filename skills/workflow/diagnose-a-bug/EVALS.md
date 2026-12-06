# Evals: diagnose-a-bug

Run with a realistic project and check every line.

## Pass criteria
- The agent performs step 1: Reproduce the bug with a command or test that fails every time.
- The agent performs step 2: Minimize: remove everything not needed to see it.
- The agent performs step 3: Write 2 or 3 hypotheses ranked by likelihood.
- The agent performs step 4: Add a measurement (log, printed value) that separates the hypotheses.
- The agent performs step 5: Fix the cause, not the symptom.
- The agent performs step 6: Keep the reproduction as a permanent test.

## Rule checks
- Change one thing at a time.
- No fix before reproducing.
- If you cannot reproduce, say so and ask for more details.

## Output check
- The final answer contains: Cause in 3 lines, the fix, a regression test.
