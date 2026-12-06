# Evals: cors-config

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: configure cors.”

**Pass when:**
- Origins listed
- Tested from a blocked site
- Methods limited

## Scenario 2: repair
**Prompt:** “Here is the current state: All origins allowed. Improve it.”

**Pass when:**
- The result moves toward: Only your own site origin
- Origins listed
- Tested from a blocked site
- Methods limited

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: List allowed origins
- The agent says what it skipped and why
