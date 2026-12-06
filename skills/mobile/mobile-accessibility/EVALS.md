# Evals: mobile-accessibility

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: accessible mobile apps.”

**Pass when:**
- Tested with a screen reader
- Large text works
- Contrast checked

## Scenario 2: repair
**Prompt:** “Here is the current state: Unlabeled icon buttons. Improve it.”

**Pass when:**
- The result moves toward: Buttons with spoken labels
- Tested with a screen reader
- Large text works
- Contrast checked

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Screen reader labels on controls
- The agent says what it skipped and why
