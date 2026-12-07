# Evals: ruby-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up ruby.”

**Pass when:**
- Query counts low
- Batches used
- Profile reviewed

## Scenario 2: repair
**Prompt:** “Here is the current state: Load a million records at once. Improve it.”

**Pass when:**
- The result moves toward: find_each
- Query counts low
- Batches used
- Profile reviewed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Avoid N+1 with eager loading
- The agent says what it skipped and why
