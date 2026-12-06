# Evals: video-scripts

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: short video scripts.”

**Pass when:**
- Hook tested
- Length respected
- Call to action present

## Scenario 2: repair
**Prompt:** “Here is the current state: Long introduction. Improve it.”

**Pass when:**
- The result moves toward: Direct question in the first second
- Hook tested
- Length respected
- Call to action present

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Hook within 3 seconds
- The agent says what it skipped and why
