# Evals: schema-review

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: review schema changes.”

**Pass when:**
- Reviewer assigned
- Migration plan written
- Indexes justified

## Scenario 2: repair
**Prompt:** “Here is the current state: Merge a schema change unreviewed. Improve it.”

**Pass when:**
- The result moves toward: Review checklist
- Reviewer assigned
- Migration plan written
- Indexes justified

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Check names, types and constraints
- The agent says what it skipped and why
