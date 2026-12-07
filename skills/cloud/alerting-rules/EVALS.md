# Evals: alerting-rules

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: alerts people respond to.”

**Pass when:**
- Every alert actionable
- Runbooks linked
- Noise reviewed

## Scenario 2: repair
**Prompt:** “Here is the current state: Alert on every error. Improve it.”

**Pass when:**
- The result moves toward: Alert when users are affected
- Every alert actionable
- Runbooks linked
- Noise reviewed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Alert on user impact
- The agent says what it skipped and why
