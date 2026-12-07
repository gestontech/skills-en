# Evals: csharp-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid .net security traps.”

**Pass when:**
- No string-built SQL
- Secrets outside code
- Forgery protection on

## Scenario 2: repair
**Prompt:** “Here is the current state: Connection string in source. Improve it.”

**Pass when:**
- The result moves toward: Vault reference
- No string-built SQL
- Secrets outside code
- Forgery protection on

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use parameterized queries
- The agent says what it skipped and why
