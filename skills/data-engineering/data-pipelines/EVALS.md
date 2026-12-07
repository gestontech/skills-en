# Evals: data-pipelines

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: build reliable pipelines.”

**Pass when:**
- Rerun produces the same result
- Counts logged
- Alerts set

## Scenario 2: repair
**Prompt:** “Here is the current state: One script that does everything. Improve it.”

**Pass when:**
- The result moves toward: Three small stages
- Rerun produces the same result
- Counts logged
- Alerts set

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Make each step idempotent
- The agent says what it skipped and why
