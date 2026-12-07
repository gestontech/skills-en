# Evals: elixir-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use processes well.”

**Pass when:**
- Supervision tree documented
- Timeouts set
- Mailboxes bounded

## Scenario 2: repair
**Prompt:** “Here is the current state: Unsupervised spawn. Improve it.”

**Pass when:**
- The result moves toward: Supervised task
- Supervision tree documented
- Timeouts set
- Mailboxes bounded

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Model state with GenServer
- The agent says what it skipped and why
