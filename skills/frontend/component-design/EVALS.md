# Evals: component-design

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: build reusable components.”

**Pass when:**
- Props under 8
- Reused at least twice
- Readable story or example

## Scenario 2: repair
**Prompt:** “Here is the current state: One component with 30 props. Improve it.”

**Pass when:**
- The result moves toward: Small parts composed together
- Props under 8
- Reused at least twice
- Readable story or example

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One component, one job
- The agent says what it skipped and why
