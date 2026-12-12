# Evals: contributing-guide

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a contribution guide.”

**Pass when:**
- Explain how to set up and run tests
- Describe how to propose a change
- List the style rules

## Scenario 2: repair
**Prompt:** “Here is the current state: No instructions, so contributors guess. Improve it.”

**Pass when:**
- The result moves toward: CONTRIBUTING.md with setup, tests and pull request rules
- Explain how to set up and run tests
- Describe how to propose a change
- List the style rules

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Explain how to set up and run tests
- The agent says what it skipped and why
