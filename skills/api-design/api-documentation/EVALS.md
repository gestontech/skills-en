# Evals: api-documentation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: documentation developers love.”

**Pass when:**
- Quick start works
- Examples run
- Docs generated from the spec

## Scenario 2: repair
**Prompt:** “Here is the current state: Reference only with no examples. Improve it.”

**Pass when:**
- The result moves toward: Examples first
- Quick start works
- Examples run
- Docs generated from the spec

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Start with a quick start
- The agent says what it skipped and why
