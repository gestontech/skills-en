# Evals: groovy-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use groovy concurrency.”

**Pass when:**
- Immutable data
- Timeouts set
- No races

## Scenario 2: repair
**Prompt:** “Here is the current state: Shared maps with no locks. Improve it.”

**Pass when:**
- The result moves toward: Immutable data
- Immutable data
- Timeouts set
- No races

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Java executors or GPars
- The agent says what it skipped and why
