# Evals: rtl-support

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: support right-to-left languages.”

**Pass when:**
- Use logical properties such as margin-inline-start
- Set dir on the document
- Mirror layout and icons that imply direction

## Scenario 2: repair
**Prompt:** “Here is the current state: margin-left and hard-coded left alignment. Improve it.”

**Pass when:**
- The result moves toward: margin-inline-start and dir="rtl" support
- Use logical properties such as margin-inline-start
- Set dir on the document
- Mirror layout and icons that imply direction

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use logical properties such as margin-inline-start
- The agent says what it skipped and why
