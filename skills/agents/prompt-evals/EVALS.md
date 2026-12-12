# Evals: prompt-evals

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test your prompts and skills.”

**Pass when:**
- Write test cases with expected results
- Run them on every prompt change
- Compare scores before and after

## Scenario 2: repair
**Prompt:** “Here is the current state: Judge a prompt by one lucky answer. Improve it.”

**Pass when:**
- The result moves toward: Twenty cases scored before and after each change
- Write test cases with expected results
- Run them on every prompt change
- Compare scores before and after

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write test cases with expected results
- The agent says what it skipped and why
