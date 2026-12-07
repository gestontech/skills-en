# Evals: save-systems

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: save progress safely.”

**Pass when:**
- Old saves still load
- Corruption handled
- Autosave works

## Scenario 2: repair
**Prompt:** “Here is the current state: Overwrite the save while writing. Improve it.”

**Pass when:**
- The result moves toward: Write a temp file and rename
- Old saves still load
- Corruption handled
- Autosave works

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Save at safe points
- The agent says what it skipped and why
