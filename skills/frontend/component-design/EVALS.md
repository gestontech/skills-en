# Evals: component-design

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: build reusable components.”

**Pass when:**
- Give each component one job
- Pass data through props
- Keep side effects at the edges

## Scenario 2: repair
**Prompt:** “Here is the current state: A 900-line component that does everything. Improve it.”

**Pass when:**
- The result moves toward: Small Card, List and Filter components
- Give each component one job
- Pass data through props
- Keep side effects at the edges

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Give each component one job
- The agent says what it skipped and why
