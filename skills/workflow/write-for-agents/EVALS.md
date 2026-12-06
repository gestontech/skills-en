# Evals: write-for-agents

Run with a realistic project and check every line.

## Pass criteria
- The agent performs step 1: Write the mission in one sentence.
- The agent performs step 2: List the exact commands (run, test, check).
- The agent performs step 3: Write rules as measurable actions.
- The agent performs step 4: Put rare details in separate files with a link.
- The agent performs step 5: Reread and delete any sentence that does not change behavior.

## Rule checks
- Under 100 lines per instructions file.
- No “be professional”: give a criterion.
- A skill description says when to use it.

## Output check
- The final answer contains: A short, testable instructions file.
