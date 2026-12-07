# Evals: push-delivery

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make push messages reliable.”

**Pass when:**
- Tokens refreshed
- Invalid tokens pruned
- Real devices tested

## Scenario 2: repair
**Prompt:** “Here is the current state: Send to stale tokens forever. Improve it.”

**Pass when:**
- The result moves toward: Prune failures
- Tokens refreshed
- Invalid tokens pruned
- Real devices tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Register tokens on each launch
- The agent says what it skipped and why
