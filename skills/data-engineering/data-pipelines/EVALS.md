# Evals: data-pipelines

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: build reliable pipelines.”

**Pass when:**
- Make every step idempotent
- Validate data at the boundaries
- Retry safely and alert on failures

## Scenario 2: repair
**Prompt:** “Here is the current state: A single script that fails halfway and leaves partial data. Improve it.”

**Pass when:**
- The result moves toward: Small steps with retries and row count checks
- Make every step idempotent
- Validate data at the boundaries
- Retry safely and alert on failures

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Make every step idempotent
- The agent says what it skipped and why
