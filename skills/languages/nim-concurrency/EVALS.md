# Evals: nim-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use nim concurrency.”

**Pass when:**
- Threads enabled on purpose
- Globals avoided
- Async used for I/O

## Scenario 2: repair
**Prompt:** “Here is the current state: Share a global var across threads. Improve it.”

**Pass when:**
- The result moves toward: Channels
- Threads enabled on purpose
- Globals avoided
- Async used for I/O

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Enable threads explicitly
- The agent says what it skipped and why
