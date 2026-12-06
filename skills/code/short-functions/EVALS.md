# Evals: short-functions

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: simple functions.”

**Pass when:**
- Readable at a glance
- No deep nesting
- Few parameters

## Scenario 2: repair
**Prompt:** “Here is the current state: A 200-line function. Improve it.”

**Pass when:**
- The result moves toward: Five 20-line functions
- Readable at a glance
- No deep nesting
- Few parameters

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One function, one job
- The agent says what it skipped and why
