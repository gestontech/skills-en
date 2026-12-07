# Evals: deprecation-policy

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: retire components without chaos.”

**Pass when:**
- Notice period set
- Migration documented
- Removal date public

## Scenario 2: repair
**Prompt:** “Here is the current state: Remove a component with no warning. Improve it.”

**Pass when:**
- The result moves toward: Deprecate then remove
- Notice period set
- Migration documented
- Removal date public

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Announce early
- The agent says what it skipped and why
