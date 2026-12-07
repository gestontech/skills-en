# Evals: crystal-tooling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep crystal consistent.”

**Pass when:**
- Format enforced
- Ameba clean
- Warnings fixed

## Scenario 2: repair
**Prompt:** “Here is the current state: Skip formatting. Improve it.”

**Pass when:**
- The result moves toward: Format tool
- Format enforced
- Ameba clean
- Warnings fixed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Run crystal tool format
- The agent says what it skipped and why
