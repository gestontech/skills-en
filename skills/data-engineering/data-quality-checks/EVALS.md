# Evals: data-quality-checks

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: catch bad data early.”

**Pass when:**
- Check freshness, volume, nulls and duplicates
- Run checks on every load
- Fail loudly or quarantine bad data

## Scenario 2: repair
**Prompt:** “Here is the current state: Discover bad numbers in a board meeting. Improve it.”

**Pass when:**
- The result moves toward: A failing check blocks the publish step
- Check freshness, volume, nulls and duplicates
- Run checks on every load
- Fail loudly or quarantine bad data

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check freshness, volume, nulls and duplicates
- The agent says what it skipped and why
