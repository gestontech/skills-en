# Evals: secure-defaults

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make the safe choice the default.”

**Pass when:**
- Make the safe option the default
- Require opt-in for risky features
- Ship with no default passwords

## Scenario 2: repair
**Prompt:** “Here is the current state: A setup that ships with admin and admin. Improve it.”

**Pass when:**
- The result moves toward: Generated unique password and secure settings on
- Make the safe option the default
- Require opt-in for risky features
- Ship with no default passwords

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Make the safe option the default
- The agent says what it skipped and why
