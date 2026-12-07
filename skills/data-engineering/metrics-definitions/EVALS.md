# Evals: metrics-definitions

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: define metrics once.”

**Pass when:**
- Formula written
- Owner named
- One definition used

## Scenario 2: repair
**Prompt:** “Here is the current state: Three teams, three versions of “active user”. Improve it.”

**Pass when:**
- The result moves toward: One metric catalog
- Formula written
- Owner named
- One definition used

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write each metric’s formula
- The agent says what it skipped and why
