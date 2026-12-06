# Evals: logging

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: useful logs.”

**Pass when:**
- Logs readable
- No passwords
- Levels used

## Scenario 2: repair
**Prompt:** “Here is the current state: console.log everywhere. Improve it.”

**Pass when:**
- The result moves toward: Logger with levels
- Logs readable
- No passwords
- Levels used

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Levels: info, warning, error
- The agent says what it skipped and why
