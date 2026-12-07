# Evals: mobile-feature-flags

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: roll out features safely on mobile.”

**Pass when:**
- Offline handled
- Cache used
- Flags cleaned up

## Scenario 2: repair
**Prompt:** “Here is the current state: Ship code that cannot be disabled. Improve it.”

**Pass when:**
- The result moves toward: A remote switch
- Offline handled
- Cache used
- Flags cleaned up

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Default off
- The agent says what it skipped and why
