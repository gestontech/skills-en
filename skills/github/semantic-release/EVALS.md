# Evals: semantic-release

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: automatic, predictable versions.”

**Pass when:**
- Use major.minor.patch with clear meaning
- Bump major for breaking changes
- Generate versions and notes from commits

## Scenario 2: repair
**Prompt:** “Here is the current state: Version 1.0.1 that removes a feature. Improve it.”

**Pass when:**
- The result moves toward: 2.0.0 for the breaking change, 1.4.1 for the fix
- Use major.minor.patch with clear meaning
- Bump major for breaking changes
- Generate versions and notes from commits

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use major.minor.patch with clear meaning
- The agent says what it skipped and why
