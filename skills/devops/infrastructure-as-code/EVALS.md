# Evals: infrastructure-as-code

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: describe infrastructure in files.”

**Pass when:**
- Environment rebuildable
- Changes reviewed
- No drift

## Scenario 2: repair
**Prompt:** “Here is the current state: Click settings in a console. Improve it.”

**Pass when:**
- The result moves toward: Reviewed configuration file
- Environment rebuildable
- Changes reviewed
- No drift

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Everything in version control
- The agent says what it skipped and why
