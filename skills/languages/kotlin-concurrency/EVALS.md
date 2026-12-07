# Evals: kotlin-concurrency

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use coroutines safely.”

**Pass when:**
- No GlobalScope
- Scopes tied to lifecycles
- Cancellation tested

## Scenario 2: repair
**Prompt:** “Here is the current state: GlobalScope.launch. Improve it.”

**Pass when:**
- The result moves toward: A scope with a lifecycle
- No GlobalScope
- Scopes tied to lifecycles
- Cancellation tested

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use structured concurrency
- The agent says what it skipped and why
