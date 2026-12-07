# Evals: app-startup-time

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: launch fast.”

**Pass when:**
- Cold start under 2 seconds
- Setup deferred
- Measured

## Scenario 2: repair
**Prompt:** “Here is the current state: Initialize every library at launch. Improve it.”

**Pass when:**
- The result moves toward: Initialize on demand
- Cold start under 2 seconds
- Setup deferred
- Measured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Defer non-essential setup
- The agent says what it skipped and why
