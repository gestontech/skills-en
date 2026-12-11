# Evals: tech-debt-management

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage technical debt.”

**Pass when:**
- List maintained
- Capacity reserved
- Impact estimated

## Scenario 2: repair
**Prompt:** “Here is the current state: Promise a big rewrite someday. Improve it.”

**Pass when:**
- The result moves toward: Steady small paydowns
- List maintained
- Capacity reserved
- Impact estimated

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep a visible debt list
- The agent says what it skipped and why
