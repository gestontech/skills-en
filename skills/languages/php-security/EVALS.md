# Evals: php-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common PHP security traps.”

**Pass when:**
- Use prepared statements and escape output
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: mysqli_query($c, "SELECT * FROM t WHERE id=$id"). Improve it.”

**Pass when:**
- The result moves toward: $stmt = $pdo->prepare("SELECT * FROM t WHERE id = ?")
- Use prepared statements and escape output
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use prepared statements and escape output
- The agent says what it skipped and why
