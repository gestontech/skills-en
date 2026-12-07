# Evals: dart-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use async dart correctly.”

**Pass when:**
- Streams cancelled
- Heavy work in isolates
- UI smooth

## Scenario 2: repair
**Prompt:** “Here is the current state: Parse a huge file on the UI thread. Improve it.”

**Pass when:**
- The result moves toward: Run it in an isolate
- Streams cancelled
- Heavy work in isolates
- UI smooth

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use async and await for I/O
- The agent says what it skipped and why
