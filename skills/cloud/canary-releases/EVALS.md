# Evals: canary-releases

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: release to a few users first.”

**Pass when:**
- Metrics compared
- Steps defined
- Abort rule set

## Scenario 2: repair
**Prompt:** “Here is the current state: Release to everyone at once. Improve it.”

**Pass when:**
- The result moves toward: Release to 5 percent first
- Metrics compared
- Steps defined
- Abort rule set

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Send 1 to 5 percent of traffic
- The agent says what it skipped and why
