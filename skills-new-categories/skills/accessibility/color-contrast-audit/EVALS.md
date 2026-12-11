# Evals: color-contrast-audit

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: audit color contrast.”

**Pass when:**
- All pairs checked
- States covered
- Dark mode checked

## Scenario 2: repair
**Prompt:** “Here is the current state: Light gray text on white. Improve it.”

**Pass when:**
- The result moves toward: Darker gray with enough contrast
- All pairs checked
- States covered
- Dark mode checked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Text needs 4.5:1, large text 3:1
- The agent says what it skipped and why
