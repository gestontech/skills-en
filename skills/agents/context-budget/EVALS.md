# Evals: context-budget

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: spend context wisely.”

**Pass when:**
- Load only what the task needs
- Summarize long history
- Start a fresh session for a new task

## Scenario 2: repair
**Prompt:** “Here is the current state: One endless session with everything pasted. Improve it.”

**Pass when:**
- The result moves toward: A fresh session with a short summary
- Load only what the task needs
- Summarize long history
- Start a fresh session for a new task

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Load only what the task needs
- The agent says what it skipped and why
