# Evals: customer-support

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: efficient support.”

**Pass when:**
- Reply quickly and say what happens next
- Keep answers in one shared place
- Tag recurring problems

## Scenario 2: repair
**Prompt:** “Here is the current state: Answer the same question by hand every day. Improve it.”

**Pass when:**
- The result moves toward: Tagged tickets and a help article for the top issue
- Reply quickly and say what happens next
- Keep answers in one shared place
- Tag recurring problems

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Reply quickly and say what happens next
- The agent says what it skipped and why
