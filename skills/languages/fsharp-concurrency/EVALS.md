# Evals: fsharp-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use f# async safely.”

**Pass when:**
- No blocking waits
- Tokens passed
- Errors handled

## Scenario 2: repair
**Prompt:** “Here is the current state: Async.RunSynchronously in a web handler. Improve it.”

**Pass when:**
- The result moves toward: Await the work
- No blocking waits
- Tokens passed
- Errors handled

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use task for .NET interop
- The agent says what it skipped and why
