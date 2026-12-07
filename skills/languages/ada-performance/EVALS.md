# Evals: ada-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: tune ada programs.”

**Pass when:**
- Checks kept by default
- Profile reviewed
- Flags documented

## Scenario 2: repair
**Prompt:** “Here is the current state: Disable all checks at once. Improve it.”

**Pass when:**
- The result moves toward: Remove checks selectively
- Checks kept by default
- Profile reviewed
- Flags documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Keep runtime checks until proven safe to remove
- The agent says what it skipped and why
