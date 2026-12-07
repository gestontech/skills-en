# Evals: erlang-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle erlang failures.”

**Pass when:**
- Supervisors restart work
- Tuples consistent
- Reasons clear

## Scenario 2: repair
**Prompt:** “Here is the current state: catch everything silently. Improve it.”

**Pass when:**
- The result moves toward: Let it crash
- Supervisors restart work
- Tuples consistent
- Reasons clear

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Return tagged tuples for expected errors
- The agent says what it skipped and why
