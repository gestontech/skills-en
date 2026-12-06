# Evals: which-skill

Run with a realistic project and check every line.

## Pass criteria
- The agent performs step 1: Ask in one sentence what the person wants to do.
- The agent performs step 2: Ask a question only if the answer changes your choice.
- The agent performs step 3: Recommend one main skill and one follow-up skill with the exact command.
- The agent performs step 4: Explain the choice in one sentence.

## Rule checks
- Never recommend more than two skills.
- Do not run the skill without approval.
- If nothing fits, say so instead of forcing a match.

## Output check
- The final answer contains: Recommended skill, next skill, reason.
