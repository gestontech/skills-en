# Evals: php-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid php security traps.”

**Pass when:**
- Statements prepared
- Passwords hashed
- Output escaped

## Scenario 2: repair
**Prompt:** “Here is the current state: Concatenate SQL strings. Improve it.”

**Pass when:**
- The result moves toward: Prepared statements
- Statements prepared
- Passwords hashed
- Output escaped

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use PDO prepared statements
- The agent says what it skipped and why
