# Evals: openapi-contracts

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: contract-first apis.”

**Pass when:**
- Spec in version control
- Lint passes
- Contract tests run

## Scenario 2: repair
**Prompt:** “Here is the current state: Docs written after the fact. Improve it.”

**Pass when:**
- The result moves toward: Spec first
- Spec in version control
- Lint passes
- Contract tests run

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write the spec first
- The agent says what it skipped and why
