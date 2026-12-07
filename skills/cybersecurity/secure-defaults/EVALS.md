# Evals: secure-defaults

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make the safe choice the default.”

**Pass when:**
- No default passwords
- Strict by default
- Opt-ins explicit

## Scenario 2: repair
**Prompt:** “Here is the current state: Admin password “admin”. Improve it.”

**Pass when:**
- The result moves toward: Forced unique credentials at setup
- No default passwords
- Strict by default
- Opt-ins explicit

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ship with the strictest settings
- The agent says what it skipped and why
