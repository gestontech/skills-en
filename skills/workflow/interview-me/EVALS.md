# Evals: interview-me

Run with a realistic project and check every line.

## Pass criteria
- The agent performs step 1: Summarize in 3 lines what you understood.
- The agent performs step 2: Ask ONE question at a time, the most important first.
- The agent performs step 3: For each question give your recommended answer so the person can just say “ok”.
- The agent performs step 4: If the answer exists in the project files, read them instead of asking.
- The agent performs step 5: Continue until goal, users, limits and risks are settled.
- The agent performs step 6: Finish with the decisions made and what remains open.

## Rule checks
- No code during the interview.
- At most four options per question.
- Stop as soon as the person says stop.

## Output check
- The final answer contains: Decision summary and open questions.
