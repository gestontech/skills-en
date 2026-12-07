# Evals: typescript-type-design

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: design clear types.”

**Pass when:**
- Illegal states unrepresentable
- Unions exhaustive
- Ids not mixed up

## Scenario 2: repair
**Prompt:** “Here is the current state: Object with six optional fields. Improve it.”

**Pass when:**
- The result moves toward: Union of three exact states
- Illegal states unrepresentable
- Unions exhaustive
- Ids not mixed up

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use discriminated unions for states
- The agent says what it skipped and why
