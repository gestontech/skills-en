# Evals: api-versioning

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: evolve an API safely.”

**Pass when:**
- Version from the first release
- Never break a published version
- Announce deprecations with dates

## Scenario 2: repair
**Prompt:** “Here is the current state: Change a response field and tell no one. Improve it.”

**Pass when:**
- The result moves toward: /v2 for the breaking change, /v1 kept for six months
- Version from the first release
- Never break a published version
- Announce deprecations with dates

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Version from the first release
- The agent says what it skipped and why
