# Evals: battery-efficiency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: be kind to the battery.”

**Pass when:**
- Wake-ups minimized
- Location use justified
- Measured

## Scenario 2: repair
**Prompt:** “Here is the current state: Poll every 5 seconds. Improve it.”

**Pass when:**
- The result moves toward: Push or batch updates
- Wake-ups minimized
- Location use justified
- Measured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Batch network calls
- The agent says what it skipped and why
