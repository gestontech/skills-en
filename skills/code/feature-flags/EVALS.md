# Evals: feature-flags

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: ship safely behind flags.”

**Pass when:**
- Flag removable
- Owner named
- Cleanup date set

## Scenario 2: repair
**Prompt:** “Here is the current state: Permanent flags nobody remembers. Improve it.”

**Pass when:**
- The result moves toward: Flag with owner and expiry
- Flag removable
- Owner named
- Cleanup date set

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One flag per feature
- The agent says what it skipped and why
