# Evals: app-evals

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: evaluate your AI feature.”

**Pass when:**
- Collect real examples with expected results
- Score with clear criteria
- Run the evals before every change

## Scenario 2: repair
**Prompt:** “Here is the current state: Test by trying five prompts by hand. Improve it.”

**Pass when:**
- The result moves toward: A 50-case suite run on every prompt change
- Collect real examples with expected results
- Score with clear criteria
- Run the evals before every change

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Collect real examples with expected results
- The agent says what it skipped and why
