# Evals: erlang-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: tune erlang systems.”

**Pass when:**
- Tracing used
- Memory watched
- Load tested

## Scenario 2: repair
**Prompt:** “Here is the current state: Guess at bottlenecks. Improve it.”

**Pass when:**
- The result moves toward: Observer
- Tracing used
- Memory watched
- Load tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use observer and tracing
- The agent says what it skipped and why
