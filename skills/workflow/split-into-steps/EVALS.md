# Evals: split-into-steps

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: split a spec into small testable steps in the right order.”

**Pass when:**
- Read the spec and list the outcomes
- Cut work into steps that each can be tested alone
- Order steps so risky ones come first

## Scenario 2: repair
**Prompt:** “Here is the current state: One giant task called build the app. Improve it.”

**Pass when:**
- The result moves toward: STEPS.md with eight small steps, each with a check
- Read the spec and list the outcomes
- Cut work into steps that each can be tested alone
- Order steps so risky ones come first

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Read the spec and list the outcomes
- The agent says what it skipped and why
