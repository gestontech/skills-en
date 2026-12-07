# Evals: ruby-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid ruby security traps.”

**Pass when:**
- Brakeman clean
- Parameters permitted
- Cookies secure

## Scenario 2: repair
**Prompt:** “Here is the current state: send with user-supplied method names. Improve it.”

**Pass when:**
- The result moves toward: Allow-list of methods
- Brakeman clean
- Parameters permitted
- Cookies secure

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use strong parameters
- The agent says what it skipped and why
