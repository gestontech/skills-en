# Evals: battery-efficiency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: be kind to the battery.”

**Pass when:**
- Reduce wake-ups and network calls
- Use location only when needed and at low accuracy
- Batch tasks

## Scenario 2: repair
**Prompt:** “Here is the current state: Poll the GPS every second. Improve it.”

**Pass when:**
- The result moves toward: Significant-change location updates
- Reduce wake-ups and network calls
- Use location only when needed and at low accuracy
- Batch tasks

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Reduce wake-ups and network calls
- The agent says what it skipped and why
