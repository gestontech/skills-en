# Evals: bash-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: avoid shell security traps.”

**Pass when:**
- No eval on input
- Temp files safe
- Secrets not in process lists

## Scenario 2: repair
**Prompt:** “Here is the current state: eval "$input". Improve it.”

**Pass when:**
- The result moves toward: Validate against an allow-list
- No eval on input
- Temp files safe
- Secrets not in process lists

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Never eval user input
- The agent says what it skipped and why
