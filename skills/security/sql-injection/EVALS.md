# Evals: sql-injection

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: prevent SQL injection.”

**Pass when:**
- Use parameterized queries
- Never build SQL by joining strings
- Give the database user least privilege

## Scenario 2: repair
**Prompt:** “Here is the current state: "SELECT * FROM users WHERE id=" + id. Improve it.”

**Pass when:**
- The result moves toward: db.query("SELECT * FROM users WHERE id = ?", [id])
- Use parameterized queries
- Never build SQL by joining strings
- Give the database user least privilege

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use parameterized queries
- The agent says what it skipped and why
