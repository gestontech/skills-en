# Evals: system-adoption-metrics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: measure system usage.”

**Pass when:**
- Usage measured
- Overrides tracked
- Goals set

## Scenario 2: repair
**Prompt:** “Here is the current state: Assume everyone uses it. Improve it.”

**Pass when:**
- The result moves toward: Usage dashboard
- Usage measured
- Overrides tracked
- Goals set

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Track component usage across products
- The agent says what it skipped and why
