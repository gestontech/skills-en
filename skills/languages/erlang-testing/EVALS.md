# Evals: erlang-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test erlang code.”

**Pass when:**
- Properties written
- Processes tested
- CI green

## Scenario 2: repair
**Prompt:** “Here is the current state: Only shell experiments. Improve it.”

**Pass when:**
- The result moves toward: EUnit
- Properties written
- Processes tested
- CI green

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use EUnit and Common Test
- The agent says what it skipped and why
