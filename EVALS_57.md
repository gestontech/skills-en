# Evals: event-driven-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: use events deliberately.”

**Pass when:**
- Consumers idempotent
- Schemas versioned
- Lag alert set

## Scenario 2: repair
**Prompt:** “Here is the current state: Commands disguised as events. Improve it.”

**Pass when:**
- The result moves toward: Facts about what happened
- Consumers idempotent
- Schemas versioned
- Lag alert set

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Name events as facts in past tense
- The agent says what it skipped and why
