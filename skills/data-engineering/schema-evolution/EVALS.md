# Evals: schema-evolution

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: change schemas without breaking readers.”

**Pass when:**
- Readers still work
- Contract versioned
- Change announced

## Scenario 2: repair
**Prompt:** “Here is the current state: Rename a column overnight. Improve it.”

**Pass when:**
- The result moves toward: Add new, deprecate old
- Readers still work
- Contract versioned
- Change announced

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Add columns, do not rename
- The agent says what it skipped and why
