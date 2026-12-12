# Evals: rebase-safely

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: rebase without regret.”

**Pass when:**
- Rebase only your own unpushed work
- Never rebase a shared branch
- Use force-with-lease if you must force push

## Scenario 2: repair
**Prompt:** “Here is the current state: Force push over a teammate's commits. Improve it.”

**Pass when:**
- The result moves toward: git push --force-with-lease on your own branch
- Rebase only your own unpushed work
- Never rebase a shared branch
- Use force-with-lease if you must force push

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Rebase only your own unpushed work
- The agent says what it skipped and why
