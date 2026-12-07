# Evals: shader-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use gpu parallelism correctly.”

**Pass when:**
- Barriers placed
- Races avoided
- Sizes justified

## Scenario 2: repair
**Prompt:** “Here is the current state: Threads writing the same location. Improve it.”

**Pass when:**
- The result moves toward: Barrier or atomic
- Barriers placed
- Races avoided
- Sizes justified

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Choose workgroup sizes deliberately
- The agent says what it skipped and why
