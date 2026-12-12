# Evals: asking-good-questions

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: ask questions that get answers.”

**Pass when:**
- State what you want to achieve
- Show what you tried
- Share the exact error and context

## Scenario 2: repair
**Prompt:** “Here is the current state: It does not work, help. Improve it.”

**Pass when:**
- The result moves toward: I expect X, I get Y, I tried A and B, what am I missing?
- State what you want to achieve
- Show what you tried
- Share the exact error and context

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: State what you want to achieve
- The agent says what it skipped and why
