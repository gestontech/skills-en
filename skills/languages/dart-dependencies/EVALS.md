# Evals: dart-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage pub packages.”

**Pass when:**
- Constraints sensible
- Outdated checked
- Packages maintained

## Scenario 2: repair
**Prompt:** “Here is the current state: Packages that have not updated in years. Improve it.”

**Pass when:**
- The result moves toward: A maintained alternative
- Constraints sensible
- Outdated checked
- Packages maintained

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Prefer maintained packages
- The agent says what it skipped and why
