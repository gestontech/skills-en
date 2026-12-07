# Evals: ada-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use ada tasking.”

**Pass when:**
- Protected objects used
- Profile chosen
- Timing documented

## Scenario 2: repair
**Prompt:** “Here is the current state: Shared variables with no protection. Improve it.”

**Pass when:**
- The result moves toward: Protected object
- Protected objects used
- Profile chosen
- Timing documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use tasks and protected objects
- The agent says what it skipped and why
