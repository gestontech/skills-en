# Evals: iam-least-privilege

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: grant only needed access.”

**Pass when:**
- No wildcard permissions
- Roles per service
- Unused access removed

## Scenario 2: repair
**Prompt:** “Here is the current state: One admin key for everything. Improve it.”

**Pass when:**
- The result moves toward: A role per service with narrow rights
- No wildcard permissions
- Roles per service
- Unused access removed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Give each service its own role
- The agent says what it skipped and why
