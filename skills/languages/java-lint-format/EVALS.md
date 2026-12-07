# Evals: java-lint-format

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep java consistent.”

**Pass when:**
- Format enforced
- Static analysis passes
- Rules in version control

## Scenario 2: repair
**Prompt:** “Here is the current state: Per-developer IDE styles. Improve it.”

**Pass when:**
- The result moves toward: Shared formatter
- Format enforced
- Static analysis passes
- Rules in version control

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use Spotless or a formatter plugin
- The agent says what it skipped and why
