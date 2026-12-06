# Evals: context-budget

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: spend context wisely.”

**Pass when:**
- Instructions under 100 lines
- No huge pasted logs
- Handoff written

## Scenario 2: repair
**Prompt:** “Here is the current state: Paste the whole repository. Improve it.”

**Pass when:**
- The result moves toward: Point to the three relevant files
- Instructions under 100 lines
- No huge pasted logs
- Handoff written

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Reference files instead of pasting them
- The agent says what it skipped and why
