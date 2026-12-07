# Evals: asking-good-questions

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: ask questions that get answers.”

**Pass when:**
- Goal stated
- Attempts listed
- Example runs

## Scenario 2: repair
**Prompt:** “Here is the current state: “It does not work, help”. Improve it.”

**Pass when:**
- The result moves toward: Goal, attempt, error, minimal example
- Goal stated
- Attempts listed
- Example runs

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: State your goal
- The agent says what it skipped and why
