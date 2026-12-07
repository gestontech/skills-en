# Evals: csharp-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: write correct async c#.”

**Pass when:**
- No sync over async
- Tokens passed
- No deadlocks

## Scenario 2: repair
**Prompt:** “Here is the current state: task.Result inside a request. Improve it.”

**Pass when:**
- The result moves toward: await the task
- No sync over async
- Tokens passed
- No deadlocks

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use async all the way
- The agent says what it skipped and why
