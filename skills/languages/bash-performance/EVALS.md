# Evals: bash-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up shell scripts.”

**Pass when:**
- Loops lean
- Built-ins used
- Big jobs in a better language

## Scenario 2: repair
**Prompt:** “Here is the current state: Call sed once per line. Improve it.”

**Pass when:**
- The result moves toward: One sed over the file
- Loops lean
- Built-ins used
- Big jobs in a better language

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Avoid subshells in loops
- The agent says what it skipped and why
