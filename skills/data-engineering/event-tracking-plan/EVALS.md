# Evals: event-tracking-plan

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: track events deliberately.”

**Pass when:**
- Plan documented
- Names consistent
- Events tested

## Scenario 2: repair
**Prompt:** “Here is the current state: Track every click. Improve it.”

**Pass when:**
- The result moves toward: Track the key actions
- Plan documented
- Names consistent
- Events tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Name events as object plus action
- The agent says what it skipped and why
