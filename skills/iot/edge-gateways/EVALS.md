# Evals: edge-gateways

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: aggregate at the edge.”

**Pass when:**
- Buffer tested
- Bandwidth reduced
- Remote update works

## Scenario 2: repair
**Prompt:** “Here is the current state: Send every raw reading. Improve it.”

**Pass when:**
- The result moves toward: Aggregate locally
- Buffer tested
- Bandwidth reduced
- Remote update works

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Buffer data during outages
- The agent says what it skipped and why
