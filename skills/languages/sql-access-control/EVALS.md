# Evals: sql-access-control

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: limit what each role can do.”

**Pass when:**
- Roles narrow
- No admin credentials in apps
- Parameters used

## Scenario 2: repair
**Prompt:** “Here is the current state: Application connects as the owner. Improve it.”

**Pass when:**
- The result moves toward: A restricted role
- Roles narrow
- No admin credentials in apps
- Parameters used

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use least-privilege roles
- The agent says what it skipped and why
