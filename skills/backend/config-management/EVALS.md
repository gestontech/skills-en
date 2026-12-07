# Evals: config-management

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage configuration.”

**Pass when:**
- Startup validates config
- Defaults safe
- Settings documented

## Scenario 2: repair
**Prompt:** “Here is the current state: Crash later on a missing variable. Improve it.”

**Pass when:**
- The result moves toward: Fail at startup with a clear message
- Startup validates config
- Defaults safe
- Settings documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Separate config from code
- The agent says what it skipped and why
