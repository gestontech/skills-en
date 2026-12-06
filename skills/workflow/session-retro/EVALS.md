# Evals: session-retro

Run with a realistic project and check every line.

## Pass criteria
- The agent performs step 1: Reread the session and note each blockage or repeated error.
- The agent performs step 2: For each, find the cause: missing instruction, missing test, wrong tool.
- The agent performs step 3: Propose one concrete fix (a line in AGENTS.md, a test, a script).
- The agent performs step 4: Rank from most to least costly.

## Rule checks
- Five proposals at most.
- Each proposal is an action under 10 minutes.
- Apply nothing without approval.

## Output check
- The final answer contains: List of up to 5 improvements.
