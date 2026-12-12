# Evals: iam-least-privilege

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: grant only needed access.”

**Pass when:**
- Give each role only the permissions it needs
- Use roles, not shared users
- Review access regularly

## Scenario 2: repair
**Prompt:** “Here is the current state: Admin access for the whole team. Improve it.”

**Pass when:**
- The result moves toward: A read-only role for the reporting job
- Give each role only the permissions it needs
- Use roles, not shared users
- Review access regularly

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Give each role only the permissions it needs
- The agent says what it skipped and why
