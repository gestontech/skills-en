# Evals: cloud-architecture-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: design simple cloud systems.”

**Pass when:**
- Diagram exists
- Environments isolated
- Single points of failure listed

## Scenario 2: repair
**Prompt:** “Here is the current state: Self-host every component. Improve it.”

**Pass when:**
- The result moves toward: Use managed database and queue
- Diagram exists
- Environments isolated
- Single points of failure listed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Start with managed services
- The agent says what it skipped and why
