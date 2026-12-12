# Evals: file-upload-safety

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: accept uploads safely.”

**Pass when:**
- Check type by content, not by extension
- Limit size and count
- Store files outside the web root with random names

## Scenario 2: repair
**Prompt:** “Here is the current state: Save the upload under its original name in /public. Improve it.”

**Pass when:**
- The result moves toward: Random name, size cap, content type check, private storage
- Check type by content, not by extension
- Limit size and count
- Store files outside the web root with random names

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check type by content, not by extension
- The agent says what it skipped and why
