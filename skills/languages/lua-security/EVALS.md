# Evals: lua-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: sandbox lua safely.”

**Pass when:**
- Sandbox defined
- No shell with user input
- Limits set

## Scenario 2: repair
**Prompt:** “Here is the current state: load(user_code). Improve it.”

**Pass when:**
- The result moves toward: Run in a restricted environment
- Sandbox defined
- No shell with user input
- Limits set

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Never load untrusted code in the full environment
- The agent says what it skipped and why
