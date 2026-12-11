# Evals: focus-management

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: move focus on purpose.”

**Pass when:**
- Dialog focus trapped correctly
- Skip link present
- Focus restored

## Scenario 2: repair
**Prompt:** “Here is the current state: Dialog opens and focus stays behind. Improve it.”

**Pass when:**
- The result moves toward: Focus moves in
- Dialog focus trapped correctly
- Skip link present
- Focus restored

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Move focus into dialogs and back on close
- The agent says what it skipped and why
