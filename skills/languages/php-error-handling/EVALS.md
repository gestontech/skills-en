# Evals: php-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle php errors.”

**Pass when:**
- display_errors off
- Errors logged
- Handler registered

## Scenario 2: repair
**Prompt:** “Here is the current state: Warnings printed to visitors. Improve it.”

**Pass when:**
- The result moves toward: Logged and generic page
- display_errors off
- Errors logged
- Handler registered

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Turn errors into exceptions
- The agent says what it skipped and why
