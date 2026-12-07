# Evals: localization-mobile

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: localize apps well.”

**Pass when:**
- Strings external
- Plurals correct
- Layout survives long text

## Scenario 2: repair
**Prompt:** “Here is the current state: Concatenated sentences. Improve it.”

**Pass when:**
- The result moves toward: Full translatable messages
- Strings external
- Plurals correct
- Layout survives long text

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Externalize strings
- The agent says what it skipped and why
