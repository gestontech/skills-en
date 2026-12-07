# Evals: workflow-orchestration

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: schedule and monitor workflows.”

**Pass when:**
- Dependencies explicit
- Retries bounded
- Alerts set

## Scenario 2: repair
**Prompt:** “Here is the current state: Cron jobs that assume order. Improve it.”

**Pass when:**
- The result moves toward: Dependency graph with retries
- Dependencies explicit
- Retries bounded
- Alerts set

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Express dependencies explicitly
- The agent says what it skipped and why
