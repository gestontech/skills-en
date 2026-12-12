# Evals: input-validation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: never trust input.”

**Pass when:**
- Validate on the server, always
- Allow known good values instead of blocking bad ones
- Check type, length and range

## Scenario 2: repair
**Prompt:** “Here is the current state: Trust the form because the browser checked it. Improve it.”

**Pass when:**
- The result moves toward: Server schema check returning a 400 with the reason
- Validate on the server, always
- Allow known good values instead of blocking bad ones
- Check type, length and range

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Validate on the server, always
- The agent says what it skipped and why
