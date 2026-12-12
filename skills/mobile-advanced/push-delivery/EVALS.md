# Evals: push-delivery

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make push messages reliable.”

**Pass when:**
- Handle tokens refresh and removal
- Choose the right priority
- Do not rely on push for critical data

## Scenario 2: repair
**Prompt:** “Here is the current state: Assume every push arrives. Improve it.”

**Pass when:**
- The result moves toward: Fall back to a sync on app open
- Handle tokens refresh and removal
- Choose the right priority
- Do not rely on push for critical data

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Handle tokens refresh and removal
- The agent says what it skipped and why
