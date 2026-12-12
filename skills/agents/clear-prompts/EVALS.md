# Evals: clear-prompts

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: write good requests.”

**Pass when:**
- State the outcome you want
- Give constraints and an example
- Say what done looks like

## Scenario 2: repair
**Prompt:** “Here is the current state: Make it better. Improve it.”

**Pass when:**
- The result moves toward: Add pagination to the users endpoint, 20 per page, with tests
- State the outcome you want
- Give constraints and an example
- Say what done looks like

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: State the outcome you want
- The agent says what it skipped and why
