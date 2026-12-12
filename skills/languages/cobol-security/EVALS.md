# Evals: cobol-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid common COBOL security traps.”

**Pass when:**
- Validate field lengths and numeric data before use
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 2: repair
**Prompt:** “Here is the current state: moving unchecked input into a fixed field. Improve it.”

**Pass when:**
- The result moves toward: checking the length and class first
- Validate field lengths and numeric data before use
- Validate and encode all untrusted input
- Keep secrets out of the source code

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Validate field lengths and numeric data before use
- The agent says what it skipped and why
