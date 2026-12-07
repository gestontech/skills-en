# Evals: elixir-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: tune elixir apps.”

**Pass when:**
- Benchmarks exist
- Mailbox sizes watched
- Hot paths known

## Scenario 2: repair
**Prompt:** “Here is the current state: Send huge structures in messages. Improve it.”

**Pass when:**
- The result moves toward: Send ids and read from ETS
- Benchmarks exist
- Mailbox sizes watched
- Hot paths known

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Measure with Benchee
- The agent says what it skipped and why
