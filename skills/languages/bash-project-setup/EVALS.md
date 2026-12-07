# Evals: bash-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: write maintainable shell scripts.”

**Pass when:**
- Strict mode on
- Usage printed
- Script under 200 lines

## Scenario 2: repair
**Prompt:** “Here is the current state: Long script with no options handling. Improve it.”

**Pass when:**
- The result moves toward: Small script with a usage message
- Strict mode on
- Usage printed
- Script under 200 lines

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Start with a bash shebang via env
- The agent says what it skipped and why
