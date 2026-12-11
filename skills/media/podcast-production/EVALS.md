# Evals: podcast-production

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: produce a podcast.”

**Pass when:**
- Format defined
- Audio consistent
- Schedule kept

## Scenario 2: repair
**Prompt:** “Here is the current state: Publish when you feel like it. Improve it.”

**Pass when:**
- The result moves toward: Fixed schedule
- Format defined
- Audio consistent
- Schedule kept

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define show format
- The agent says what it skipped and why
